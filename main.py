import os
import re
import yt_dlp
import whisper
import gradio as gr
from transformers import pipeline
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

# -----------------------------
# Load Models (only once)
# -----------------------------

whisper_model = whisper.load_model("base")  # small & fast
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6",
    device="cpu"
)

# -----------------------------
# Extract Video ID
# -----------------------------

def extract_video_id(url):
    regex = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(regex, url)
    return match.group(1) if match else None


# -----------------------------
# Download Audio
# -----------------------------

def download_audio(video_url):
    video_id = extract_video_id(video_url)
    if not video_id:
        return None

    output_template = f"{video_id}.%(ext)s"

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_template,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

        final_file = f"{video_id}.mp3"

        if os.path.exists(final_file):
            return final_file
        else:
            return None

    except Exception as e:
        print("Download failed:", e)
        return None


# -----------------------------
# Transcribe with Whisper
# -----------------------------

def transcribe_audio(audio_path):
    result = whisper_model.transcribe(audio_path)
    return result["text"]


# -----------------------------
# Summarize Text
# -----------------------------

def summarize_text(text):
    text = text[:4000]  # prevent model overflow
    summary = summarizer(
        text,
        max_length=150,
        min_length=40,
        do_sample=False
    )
    return summary[0]["summary_text"]


# -----------------------------
# Main Function
# -----------------------------

def summarize_youtube(video_url):
    try:
        audio_file = download_audio(video_url)

        if not audio_file:
            return "Audio download failed. Video may be restricted or blocked."

        transcript = transcribe_audio(audio_file)
        summary = summarize_text(transcript)

        if os.path.exists(audio_file):
            os.remove(audio_file)

        return summary

    except Exception as e:
        return f"Error occurred:\n{str(e)}"


# -----------------------------
# Gradio Interface
# -----------------------------

gr.close_all()

demo = gr.Interface(
    fn=summarize_youtube,
    inputs=gr.Textbox(label="Enter YouTube URL", lines=1),
    outputs=gr.Textbox(label="Summarized Text", lines=6),
    title="YouTube AI Summarizer",
    description="Downloads audio, transcribes using Whisper, and generates summary."
)

demo.launch()