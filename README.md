# 🤖 AI Video Assistant & Meeting Companion

An intelligent, production-grade video and audio analysis platform. Paste any YouTube URL or upload a local audio/video file to automatically download, slice, transcribe, and index it into a local vector database. You can then view structured summaries, key takeaways, action items, and query a built-in RAG chatbot to chat with your recording.

---

## 🌟 Key Features

- **Double Input Options**: Transcribe either a **YouTube URL** (via `yt-dlp`) or **Local Audio/Video Upload** (`mp3`, `wav`, `m4a`, `mp4`, etc.).
- **Bilingual Processing Support**:
  - **English Pipeline**: Leverages a local `Whisper` model for offline transcription.
  - **Hinglish Pipeline**: Leverages the `Sarvam AI` translation and transcription API to translate spoken Hindi/Hinglish audio directly to English text.
- **Cognitive Insights Extraction**: Re-uses Mistral AI LLM (`mistral-small-latest`) to:
  - Generate a professional video title.
  - Write an executive-level summarized report of the transcript.
  - Formulate structured lists of **Action Items** (with owners & deadlines), **Key Decisions**, and **Open/Follow-up Questions**.
- **Interactive Chat with Video (RAG)**: Automatically slices transcripts into text chunks, builds embeddings (using local `all-MiniLM-L6-v2`), loads them into a local `Chroma` vector database, and boots a LangChain-powered RAG pipeline allowing users to query/chat about the meeting transcript directly.
- **Premium Web Dashboard**: A highly polished, custom-styled dark mode Streamlit dashboard interface.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[YouTube URL / Local Audio] --> B[audio_processor]
    B -->|Convert & Slice| C[Audio Chunks .wav]
    C -->|English / Local| D[Whisper STT Model]
    C -->|Hinglish / Translation| E[Sarvam AI STT API]
    D --> F[Full Transcript]
    E --> F[Full Transcript]
    F --> G[summarise & title]
    F --> H[extractor: Actions/Decisions/Questions]
    F --> I[vector_stores: Chroma DB Index]
    I --> J[rag_engine: Mistral LLM]
    K[Streamlit UI / CLI input] --> J
    J --> L[Conversational Answers]
```

---

## 🛠️ Prerequisites & Setup

### 1. Install FFmpeg
The backend uses **FFmpeg** for audio format conversion and slicing. 
- **Windows**: A pre-bundled copy of `ffmpeg.exe`, `ffplay.exe`, and `ffprobe.exe` is already placed in the `tools/` folder. The application automatically appends this folder to the system `PATH` at runtime.
- **macOS / Linux**: Ensure FFmpeg is installed globally:
  ```bash
  # macOS
  brew install ffmpeg

  # Linux (Ubuntu/Debian)
  sudo apt update && sudo apt install -y ffmpeg
  ```

### 2. Python Environment
Recommended: **Python 3.10** or **Python 3.11**.

---

## 🚀 Installation Guide

1. Clone or copy the project files to your local workspace.
2. Open your terminal in the project root directory.
3. Activate the Python virtual environment:
   - **Windows (PowerShell)**:
     ```powershell
     # If utilizing the pre-bundled virtual environment
     .\venv\python.exe -m pip install -r requirements.txt
     ```
   - **Windows (CMD)**:
     ```cmd
     venv\Scripts\python.exe -m pip install -r requirements.txt
     ```
   - **macOS / Linux**:
     ```bash
     source venv/bin/activate
     pip install -r requirements.txt
     ```

---

## 🔑 Environment Configuration

Create a file named `.env` in the project root directory (this file is ignored by Git in `.gitignore`):

```ini
# Mistral API Key (Required for summary, extraction, and RAG chatbot)
MISTRAL_API_KEY="your-mistral-api-key-here"

# Whisper Local Model Selection (Options: tiny, base, small, medium, large)
WHISPER_MODEL="small"

# Sarvam API Key (Only required for Hinglish transcription/translation pipeline)
SARVAM_API_KEY="your-sarvam-api-key-here"
SARVAM_STT_MODEL="saaras:v2.5"
```

---

## 🖥️ Running the Application

### Option A: Premium Streamlit Web UI (Recommended)
Launch the Streamlit web dashboard:
```bash
.\venv\python.exe -m streamlit run app.py
```
*The web interface will spin up in your default web browser (usually at `http://localhost:8501`).*

### Option B: Command Line Interface (CLI)
Run the CLI interactive pipeline:
```bash
# On Windows, run with UTF-8 encoding environment variable to support emoji prints:
$env:PYTHONIOENCODING="utf-8"
.\venv\python.exe main.py
```
*The CLI will prompt you to enter the URL/Path and language choice, outputs summaries/actions/questions directly to the terminal, and enters a live interactive chat loop with your RAG model.*

---

## 📁 Project Structure

```
AI_Video_Assistant/
│
├── core/
│   ├── extractor.py       # Actions, Decisions, Questions extraction logic
│   ├── rag_engine.py      # LangChain + Mistral RAG pipeline & chat functions
│   ├── summarise.py       # Title and Map-Reduce summarizing chains
│   └── vector_stores.py   # Embedding setup & local Chroma DB indexing
│
├── downloads/             # Temp directory for downloaded & converted WAV files [Git Ignored]
├── tools/                 # Pre-bundled FFmpeg binaries for Windows
├── utils/
│   └── audio_processor.py # YouTube audio acquisition, conversions & WAV chunking
│
├── venv/                  # Local Python virtual environment [Git Ignored]
├── vector_db/             # SQLite/Chroma local database files [Git Ignored]
│
├── .env                   # Sensitive credentials & API Keys [Git Ignored]
├── .gitignore             # Git exclusion rules
├── app.py                 # Premium Streamlit UI entry point
├── main.py                # Command-Line Interface entry point
├── requirements.txt       # Project python dependencies
└── README.md              # Project documentation
```

---

## 🔍 Troubleshooting & FAQs

> [!IMPORTANT]
> **Windows Terminal Emoji Errors (`UnicodeEncodeError`)**
> If running `main.py` directly on Windows, the console might crash when printing Unicode emojis. Execute `$env:PYTHONIOENCODING="utf-8"` in your PowerShell session before running Python to force UTF-8 output encoding.

> [!NOTE]
> **GPU vs CPU for Whisper**
> By default, the application runs HuggingFace Embeddings and Whisper on CPU (FP32 precision). First-time runs will download the local Whisper models (like `small`) and HuggingFace sentence transformer models, which might take a few moments.

> [!WARNING]
> **yt-dlp Javascript Runtime Warning**
> You might see a warning from `yt-dlp` regarding a lack of a supported JavaScript runtime. This is normal and does not block audio downloads for general YouTube URLs.
