from dotenv import load_dotenv
load_dotenv()   # MUST be before any core/ imports

from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarise import summarize, generate_title
from core.extractor import extract_action_item, extract_key_decisions, extract_questions


import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')



# Determine the source (URL or file)
if len(sys.argv) > 1:
    source = sys.argv[1]
else:
    source = input("Enter YouTube URL or local audio/video file path: ").strip()
    if not source:
        source = "https://www.youtube.com/watch?v=r6zFZQm0hcc"
        print(f"No source provided. Using default test video: {source}")

# Determine the language/engine
if len(sys.argv) > 2:
    language = sys.argv[2]
else:
    language = input("Enter language ('english' for Whisper or 'hinglish' for Sarvam) [default: english]: ").strip()
    if not language:
        language = "english"

print(f"\nProcessing source: {source}")
print(f"Using language: {language}\n")

chunks = process_input(source)

transcript = transcribe_all(chunks, language=language)
print("\n" + "=" * 60)
print("📝 FULL TRANSCRIPT")
print("=" * 60)
print(transcript)


title = generate_title(transcript)
summary = summarize(transcript)

print("\n" + "=" * 60)
print(f"📌 TITLE: {title}")
print("=" * 60)
print("\n📋 SUMMARY")
print("-" * 60)
print(summary)



action_items = extract_action_item(transcript)
decisions = extract_key_decisions(transcript)
questions = extract_questions(transcript)

print("\n" + "=" * 60)
print("✅ ACTION ITEMS")
print("=" * 60)
print(action_items)

print("\n" + "=" * 60)
print("🔑 KEY DECISIONS")
print("=" * 60)
print(decisions)

print("\n" + "=" * 60)
print("❓ OPEN QUESTIONS")
print("=" * 60)
print(questions)