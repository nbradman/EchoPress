import tempfile
import os
import whisper
import yt_dlp

# Load Whisper model once
model = whisper.load_model("base")

# Update this with the full path to your exported cookies file
COOKIE_FILE_PATH = "/Users/nicholasbradman/Desktop/EchoPress/cookies/www.youtube.com_cookies.txt"  # <--- CHANGE THIS

def transcribe_file(file):
    print("Saving uploaded file to temp...")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        file.save(tmp.name)
        print(f"Transcribing {tmp.name}...")
        result = model.transcribe(tmp.name, verbose=False, word_timestamps=True)
        os.unlink(tmp.name)
    print("Transcription complete.")
    return format_transcript(result)

def transcribe_youtube(url):
    print("Creating temp directory...")
    with tempfile.TemporaryDirectory() as tmpdir:
        output_template = os.path.join(tmpdir, "audio.%(ext)s")
        audio_path = os.path.join(tmpdir, "audio.mp3")

        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_template,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'quiet': False,
            'noplaylist': True,
            'cookiefile': COOKIE_FILE_PATH,  # <-- Pass the cookies here
        }

        print(f"Downloading from YouTube: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                ydl.download([url])
            except Exception as e:
                print("[ERROR] yt-dlp download failed:", e)
                return "[Error] Could not download audio from YouTube."

        if not os.path.exists(audio_path):
            print("[ERROR] Audio file not found after download.")
            return "[Error] Audio file not found after download."

        print(f"Download complete. Starting transcription on: {audio_path}")
        try:
            result = model.transcribe(audio_path, verbose=False, word_timestamps=True)
        except Exception as e:
            print("[ERROR] Whisper transcription failed:", e)
            return "[Error] Transcription failed."

        print("Transcription completed successfully.")
        return format_transcript(result)

def format_transcript(result):
    segments = result.get("segments", [])
    lines = []
    for seg in segments:
        start = format_timestamp(seg["start"])
        text = seg["text"].strip()
        lines.append(f"[{start}] {text}")
    return "\n".join(lines)

def format_timestamp(seconds):
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02}:{m:02}:{s:02}"

