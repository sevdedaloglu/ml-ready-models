# Applications with Ready-Made ML Models

Author: Daloğlu Sevde, group 11-413a

This repository contains small applications built with ready-made (pre-trained) models for four content types plus a locally deployed LLM. No model was trained or fine-tuned; the project only runs inference, and everything runs locally on the CPU.

| Task | File | Model | Framework |
|---|---|---|---|
| Text: sentiment analysis | `text_sentiment.py` | DistilBERT (SST-2) | Hugging Face Transformers |
| Audio: speech-to-text | `audio_stt.py` | Whisper (base) | OpenAI Whisper (PyTorch) |
| Image: classification | `image_classify.py` | MobileNetV2 (ImageNet) | TensorFlow / Keras |
| Video: object detection | `video_detect.py` | YOLOv8n (COCO) | Ultralytics (PyTorch) |
| LLM (local) | `llm_chat.py` | Llama 3.2 3B | Ollama |

## Setup

```
pip install -r requirements.txt
```

You also need ffmpeg (for audio) and Ollama (for the LLM). Pull the LLM with:

```
ollama pull llama3.2:3b
```

## Usage

```
python text_sentiment.py
python audio_stt.py test.mp3
python image_classify.py test.jpg
python video_detect.py test.mp4
python llm_chat.py
python benchmark.py
```

`test.mp3`, `test.jpg` and `test.mp4` are the sample inputs included in this repository. `benchmark.py` runs all tasks and prints timing, memory use and hardware info.

## Results (16 GB RAM, CPU only)

### 1. Text: sentiment analysis
Input: four English sentences. Output: label and score.

| Sentence | Output | Score |
|---|---|---|
| I love this! | POSITIVE | 1.00 |
| This is terrible. | NEGATIVE | 1.00 |
| The movie was okay, nothing special. | NEGATIVE | 0.99 |
| The service was fast and the staff were very friendly. | POSITIVE | 1.00 |

Total time for the four sentences: 2.1 s. The model has no neutral class, so the neutral sentence leaned negative.

### 2. Audio: speech-to-text
Input: a 5-second Turkish recording. Output: "Merhaba, bu bir deneme kaydıdır." (matches what was spoken). Transcription time: 1.4 s.

### 3. Image: classification
Input: a photo of a coffee mug. Top-3 output:

| Rank | Class | Probability |
|---|---|---|
| 1 | coffee_mug | 0.84 |
| 2 | cup | 0.11 |
| 3 | pitcher | 0.03 |

Prediction time: 0.7 s.

### 4. Video: object detection
Input: a 5-second video (a computer, a chair and a person). Detections summed over all frames:

| Object | Detections |
|---|---|
| person | 125 |
| chair | 48 |
| laptop | 32 |
| bottle | 15 |

These are per-frame detection counts, not the number of distinct objects. Processing time: 3.8 s. The annotated video is written to `runs/detect/`.

### 5. LLM
Llama 3.2 3B runs locally through Ollama. Replies took about 2-6 seconds. It answers English well, but its Turkish output is weak and sometimes mixes in English words.

## Reports

The full reports are in `report_en.docx` (English) and `rapor.docx` (Turkish). They cover the library advantages, how each model works and why it was chosen, data structures, quality metrics and implementation notes.
