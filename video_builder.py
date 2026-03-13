import requests
import os
import random
from config import PEXELS_API_KEY

def download_background_video(keyword, output_path):
    headers = {"Authorization": PEXELS_API_KEY}
    try:
        response = requests.get(
            f"https://api.pexels.com/videos/search?query={keyword}&per_page=5&min_duration=30",
            headers=headers
        )
        data = response.json()
        if data.get("videos"):
            video = random.choice(data["videos"])
            video_url = video["video_files"][0]["link"]
            r = requests.get(video_url, stream=True)
            with open(output_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
            return output_path
    except Exception as e:
        print(f"⚠️ Background video download failed: {e}")
    return None

def build_video(audio_path, title, keyword, output_path):
    from moviepy import (
        AudioFileClip, ColorClip, CompositeVideoClip,
        TextClip, VideoFileClip, concatenate_videoclips
    )

    print(f"🎬 Building video: {title}")

    bg_video_path = output_path.replace(".mp4", "_bg.mp4")
    download_background_video(keyword, bg_video_path)

    audio    = AudioFileClip(audio_path)
    duration = audio.duration

    # Background
    if os.path.exists(bg_video_path):
        bg = VideoFileClip(bg_video_path).without_audio().resized((1920, 1080))
        if bg.duration < duration:
            loops = int(duration / bg.duration) + 1
            bg = concatenate_videoclips([bg] * loops)
        bg = bg.subclipped(0, duration)          # ✅ v2 method
    else:
        bg = ColorClip(size=(1920, 1080), color=[10, 10, 10]).with_duration(duration)

    # Dark overlay
    overlay = ColorClip(size=(1920, 1080), color=[0, 0, 0])\
                .with_duration(duration)\
                .with_opacity(0.5)

    # Find available font on Windows
    import subprocess
    font_path = "C:/Windows/Fonts/arial.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/calibri.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/verdana.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/tahoma.ttf"

    txt = TextClip(
        text=title[:60],
        font_size=55,
        color="white",
        font=font_path,
        size=(1600, None),
        method="caption"
    ).with_position(("center", 80)).with_duration(6)

    # Compose and export
    final = CompositeVideoClip([bg, overlay, txt]).with_audio(audio)
    final.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        threads=4,
        logger=None
    )

    # Cleanup
    audio.close()
    if os.path.exists(bg_video_path):
        os.remove(bg_video_path)

    print(f"✅ Video ready: {output_path}")
    return output_path