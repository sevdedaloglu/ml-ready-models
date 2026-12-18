"""Ses işleme: konuşmadan yazıya (OpenAI Whisper, yerelde)."""
import sys
import os
import time
import whisper

path = sys.argv[1] if len(sys.argv) > 1 else "test.mp3"
if not os.path.exists(path):
    sys.exit(f"'{path}' bulunamadı. Telefonla kısa bir ses kaydı alıp bu klasöre test.mp3 adıyla koy.")

model = whisper.load_model("base")
start = time.time()
result = model.transcribe(path, language="tr")
print("Metin:", result["text"])
print(f"Süre: {time.time() - start:.1f} sn")
