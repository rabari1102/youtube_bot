import asyncio
import edge_tts
import re

# Free Microsoft neural voices — no API key needed
VOICES = {
    "professional": "en-US-ChristopherNeural",  # deep male
    "energetic":    "en-US-GuyNeural",           # upbeat male
    "calm":         "en-US-JennyNeural",          # calm female
    "casual":       "en-US-AriaNeural",           # friendly female
    "british":      "en-GB-RyanNeural",           # british male
}

VOICE = VOICES["professional"]  # change this to your preference

def generate_voiceover(script_text, output_path):
    # Clean script — remove stage directions and timestamps
    clean = re.sub(r'\[.*?\]', '', script_text)
    clean = re.sub(r'\(\d+:\d+\)', '', clean).strip()

    print(f"🎤 Generating voice over ({len(clean)} characters)...")

    async def _generate():
        communicate = edge_tts.Communicate(clean, VOICE, rate="+10%")
        await communicate.save(output_path)

    asyncio.run(_generate())
    print(f"✅ Voice saved: {output_path}")
    return output_path