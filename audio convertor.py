import os
import subprocess
import whisper
from gtts import gTTS

# Whisper model load
model = whisper.load_model("medium")

# ---------- STEP 1: Convert any audio to wav ----------
def convert_to_wav(input_file):
    output_wav = "temp_audio.wav"
    command = ["ffmpeg", "-y", "-i", input_file, "-ar", "16000", "-ac", "1", output_wav]
    subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return output_wav

# ---------- STEP 2: Transcribe user audio ----------
def transcribe_user_audio(file_path):
    wav_file = convert_to_wav(file_path)
    result = model.transcribe(wav_file, language="hi")
    text = result["text"].strip()
    print("🎤 User Transcript:", text)
    return text

# ---------- STEP 3: Generate clean AI audio ----------
def generate_ai_audio(user_audio, output_path):
    # Step A: Transcribe
    text = transcribe_user_audio(user_audio)

    # Step B: TTS (AI voice)
    tts = gTTS(text=text, lang="hi")
    tts.save(output_path)
    print(f"✅ AI Audio saved at: {output_path}")

# ---------------- RUN ----------------
if __name__ == "__main__":
    # 👉 Input file (तेरा recorded audio)
    user_audio = r"C:\Users\Amar\Desktop\test.acc"

    # 👉 Output AI audio file
    output_audio = r"C:\Users\Amar\Desktop\ai_audio.mp3"

    generate_ai_audio(user_audio, output_audio)
