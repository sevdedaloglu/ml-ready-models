# Hazır ML Modelleriyle Uygulamalar

Bu repoda hazır (önceden eğitilmiş) modeller kullanılarak 4 farklı veri türü ve bir LLM için küçük uygulamalar yer alır. Model eğitimi yapılmamıştır, sadece inference.

| Görev | Dosya | Model | Framework |
|---|---|---|---|
| Metin: duygu analizi | `text_sentiment.py` | DistilBERT (SST-2) | Hugging Face |
| Ses: konuşmadan yazıya | `audio_stt.py` | Whisper (base) | PyTorch / OpenAI Whisper |
| Görüntü: sınıflandırma | `image_classify.py` | MobileNetV2 (ImageNet) | TensorFlow / Keras |
| Video: nesne tespiti | `video_detect.py` | YOLOv8n | Ultralytics (PyTorch) |
| LLM (yerel) | `llm_chat.py` | Llama 3.2 3B | Ollama |

## Kurulum
```
pip install -r requirements.txt
```
Ek olarak: ffmpeg (ses için) ve Ollama (LLM için) kurulmalı. LLM modeli: `ollama pull llama3.2:3b`

## Çalıştırma
```
python text_sentiment.py
python audio_stt.py test.mp3
python image_classify.py test.jpg
python video_detect.py test.mp4
python llm_chat.py
```

## 1. Metin: duygu analizi
- **Problem:** Verilen cümlenin pozitif mi negatif mi olduğunu bulmak.
- **Girdi/Çıktı:** Metin -> etiket (POSITIVE/NEGATIVE) ve güven skoru.
- **Örnek çıktı:** _(ekran görüntüsü ekle)_

## 2. Ses: konuşmadan yazıya
- **Problem:** Ses kaydındaki konuşmayı metne çevirmek.
- **Girdi/Çıktı:** mp3 dosyası -> metin.
- **Örnek çıktı:** _(ekran görüntüsü ekle)_

## 3. Görüntü: sınıflandırma
- **Problem:** Fotoğraftaki nesneyi tanımak.
- **Girdi/Çıktı:** jpg dosyası -> en olası 3 sınıf ve olasılıkları.
- **Örnek çıktı:** _(ekran görüntüsü ekle)_

## 4. Video: nesne tespiti
- **Problem:** Videodaki nesneleri bulup kutu içine almak.
- **Girdi/Çıktı:** mp4 dosyası -> işaretli video ve nesne sayıları.
- **Örnek çıktı:** _(ekran görüntüsü ekle)_

## 5. LLM
- **Problem:** Yerelde çalışan bir dil modeliyle sohbet.
- **Çalıştırma:** Ollama üzerinden, internet/üçüncü taraf sunucu gerekmez.
- **Örnek çıktı:** _(ekran görüntüsü ekle)_

## Metrikler
_(Rapordaki metrik bölümünü buraya özetle: accuracy, WER, mAP, süre, RAM/GPU kullanımı)_
