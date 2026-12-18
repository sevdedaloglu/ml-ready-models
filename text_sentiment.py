"""Metin işleme: duygu analizi (Hugging Face Transformers)."""
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english",
)

texts = [
    "I love this!",
    "This is terrible.",
    "The movie was okay, nothing special.",
    "The service was fast and the staff were very friendly.",
]

for text in texts:
    result = classifier(text)[0]
    print(f"{text} -> {result['label']} ({result['score']:.2f})")
