import speech_recognition as sr
from pydub import AudioSegment
import os

def convert_mp3_to_wav(mp3_path):
    try:
        sound = AudioSegment.from_mp3(mp3_path)
        wav_path = mp3_path.replace(".mp3", ".wav")
        sound.export(wav_path, format="wav")
        print(f"[INFO] Converted {mp3_path} to {wav_path}")
        return wav_path
    except Exception as e:
        print(f"[ERROR] Conversion failed: {e}")
        return None

def speech_to_text(audio_path):
    recognizer = sr.Recognizer()
    if audio_path.endswith(".mp3"):
        audio_path = convert_mp3_to_wav(audio_path)
        if not audio_path:
            return None
    try:
        with sr.AudioFile(audio_path) as source:
            print("[INFO] Listening to the audio...")
            audio_data = recognizer.record(source)
            print("[INFO] Recognizing speech...")
            text = recognizer.recognize_google(audio_data)
            print("\n📝 Transcribed Text:\n")
            print(text)
            with open("output_text.txt", "w", encoding="utf-8") as f:
                f.write(text)
            print("\n[INFO] Transcription saved to output_text.txt")
            return text
    except sr.UnknownValueError:
        print("[ERROR] Could not understand the audio.")
    except sr.RequestError as e:
        print(f"[ERROR] API request failed: {e}")
    except Exception as e:
        print(f"[ERROR] {e}")
    return None

if __name__ == "__main__":
    audio_file = input("Enter the path of your audio file (.wav or .mp3): ").strip()
    if os.path.exists(audio_file):
        speech_to_text(audio_file)
    else:
        print("[ERROR] File not found. Please check the path and try again.")
