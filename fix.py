content = """from google import genai
from config import GEMINI_API_KEY, CHANNEL_NICHE, TARGET_AUDIENCE

client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-2.5-flash"

def ask(prompt):
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text

def get_todays_video_ideas(count=3):
    return ask(f"Generate {count} viral YouTube video ideas for niche: {CHANNEL_NICHE}. Audience: {TARGET_AUDIENCE}. Return ONLY: TITLE: [title] KEYWORD: [keyword] for each.")

def write_full_script(title, keyword):
    return ask(f"Write 8-minute YouTube script for: {title}. Audience: {TARGET_AUDIENCE}. Keyword: {keyword}. Sections: [HOOK] [INTRO] [MAIN CONTENT 5 tips] [CTA]. 1200 words.")

def generate_seo_package(title, script):
    return ask(f"YouTube SEO for: {title}. Script: {script[:400]}. Return ONLY: OPTIMIZED_TITLE: [under 60 chars] DESCRIPTION: [150 words] TAGS: [20 tags]")
"""

with open("script_generator.py", "w") as f:
    f.write(content)

print("✅ script_generator.py updated with gemini-2.5-flash!")