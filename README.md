# 🎥 AI YouTube Video Summarizer

An end-to-end AI-powered application that downloads a YouTube video, transcribes the audio using OpenAI Whisper, and generates a concise summary using a Transformer-based NLP model.

Built using:
- Python
- OpenAI Whisper
- HuggingFace Transformers
- yt-dlp
- Gradio

---

## 📌 Features

✅ Downloads audio directly from YouTube  
✅ Transcribes speech to text using Whisper  
✅ Generates high-quality summaries using DistilBART  
✅ Interactive web interface using Gradio  
✅ Fully automated end-to-end pipeline  

---

## 🏗️ Project Architecture

1. Extract YouTube Video ID
2. Download audio using `yt-dlp`
3. Convert to MP3 using FFmpeg
4. Transcribe audio using Whisper
5. Summarize transcript using HuggingFace Transformer
6. Display output via Gradio UI

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|--------|
| Whisper | Speech-to-text transcription |
| HuggingFace Transformers | Text summarization |
| DistilBART CNN 12-6 | Summarization model |
| yt-dlp | YouTube audio extraction |
| Gradio | Web interface |
| FFmpeg | Audio conversion |

---


## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/shree0910/your-repo-name.git
cd your-repo-name
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```
### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
### ▶️ Run the Application
```bash
python main.py
```
---
## 📊 Example Workflow

**Input:**
```bash
https://www.youtube.com/watch?v=example
```
**Output:**
```bash
Summarized text generated from video transcript.
```
---
## 📸 Demo Preview
### Preview 1
<img width="1728" height="908" alt="Screenshot 2026-02-24 at 1 46 28 PM" src="https://github.com/user-attachments/assets/6e0d00e3-e475-4343-b4c3-b5444d80b1ad" />
<br><br>

### Preview 2
<img width="1728" height="920" alt="Screenshot 2026-02-24 at 1 45 10 PM" src="https://github.com/user-attachments/assets/2b38de2b-ee23-4b75-a50f-3695a543bbd3" />


---
## 👨‍💻 Author

**Shreyash Gade**
