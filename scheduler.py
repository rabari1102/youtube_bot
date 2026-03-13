import schedule
import time
import os
import re
from datetime import datetime
from script_generator import get_todays_video_ideas, write_full_script, generate_seo_package
from voice_generator import generate_voiceover
from video_builder import build_video
from youtube_uploader import upload_video
from config import VIDEOS_PER_DAY, UPLOAD_TIMES
os.makedirs("output", exist_ok=True)

def parse_ideas(ideas_text, count):
    ideas = []
    titles = re.findall(r'TITLE:\s*(.+)', ideas_text)
    keywords = re.findall(r'KEYWORD:\s*(.+)', ideas_text)
    for i in range(min(count, len(titles))):
        ideas.append({
            "title": titles[i].strip(),
            "keyword": keywords[i].strip() if i < len(keywords) else "youtube"
        })
    return ideas

def parse_seo(seo_text):
    title_match = re.search(r'OPTIMIZED_TITLE:\s*(.+)', seo_text)
    desc_match = re.search(r'DESCRIPTION:\s*([\s\S]+?)(?=TAGS:|$)', seo_text)
    tags_match = re.search(r'TAGS:\s*(.+)', seo_text)
    
    return {
        "title": title_match.group(1).strip() if title_match else "Video Title",
        "description": desc_match.group(1).strip() if desc_match else "",
        "tags": tags_match.group(1).strip().split(", ") if tags_match else []
    }

def run_full_pipeline():
    try:
        print(f"\n{'='*50}")
        print(f"🤖 AUTOPILOT STARTING — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print(f"{'='*50}\n")
        
        # Step 1: Get today's video ideas
        print("💡 Step 1: Selecting today's best video ideas...")
        ideas_text = get_todays_video_ideas(VIDEOS_PER_DAY)
        ideas = parse_ideas(ideas_text, VIDEOS_PER_DAY)
        print(f"✅ Selected {len(ideas)} ideas\n")
        
        for i, idea in enumerate(ideas):
            print(f"\n--- VIDEO {i+1}/{len(ideas)}: {idea['title']} ---")
            
            safe_name = re.sub(r'[^\w]', '_', idea['title'])[:40]
            audio_path = f"output/{safe_name}_audio.mp3"
            video_path = f"output/{safe_name}_final.mp4"
            
            try:
                # Step 2: Write script
                print(f"📝 Step 2: Writing script...")
                script = write_full_script(idea['title'], idea['keyword'])
                
                # Step 3: Generate SEO package
                print(f"🔍 Step 3: Generating SEO package...")
                seo_text = generate_seo_package(idea['title'], script)
                seo = parse_seo(seo_text)
                
                # Step 4: Generate voice over
                print(f"🎤 Step 4: Generating voice over...")
                generate_voiceover(script, audio_path)
                
                # Step 5: Build video
                print(f"🎬 Step 5: Building video...")
                build_video(audio_path, idea['title'], idea['keyword'], video_path)
                
                # Step 6: Upload to YouTube
                print(f"☁️ Step 6: Uploading to YouTube...")
                video_id = upload_video(
                    video_path,
                    seo['title'],
                    seo['description'],
                    seo['tags']
                )
                
                # Cleanup local files
                if os.path.exists(audio_path): os.remove(audio_path)
                if os.path.exists(video_path): os.remove(video_path)
                
                print(f"🎉 Video {i+1} DONE! youtube.com/watch?v={video_id}\n")
                
                # Wait between videos to avoid rate limits
                if i < len(ideas) - 1:
                    print("⏳ Waiting 5 minutes before next video...")
                    time.sleep(300)
                    
            except Exception as e:
                print(f"❌ Error on video {i+1}: {e}")
                continue
        
        print(f"\n✅ ALL DONE! {len(ideas)} videos uploaded today.")
    
    except Exception as e:
        print(f"\n❌ FATAL ERROR in pipeline: {e}")
        import traceback
        traceback.print_exc()
        return

# Schedule daily runs
for upload_time in UPLOAD_TIMES:
    # Run full batch at first scheduled time
    if upload_time == UPLOAD_TIMES[0]:
        schedule.every().day.at(upload_time).do(run_full_pipeline)

print(f"🤖 AutoPilot running. Next batch at {UPLOAD_TIMES[0]}")
print("Press Ctrl+C to stop\n")

# Run once immediately for testing (comment out after first test)
run_full_pipeline()

try:
    while True:
        schedule.run_pending()
        time.sleep(60)
except KeyboardInterrupt:
    print("\n⏹️  AutoPilot stopped by user")
except Exception as e:
    print(f"\n❌ Scheduler error: {e}")
    import traceback
    traceback.print_exc()