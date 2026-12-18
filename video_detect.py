"""Video işleme: nesne tespiti (Ultralytics YOLOv8, PyTorch)."""
import sys
import os
from collections import Counter
from ultralytics import YOLO

path = sys.argv[1] if len(sys.argv) > 1 else "test.mp4"
if not os.path.exists(path):
    sys.exit(f"'{path}' bulunamadı. Telefonla 5-10 sn'lik bir video çekip test.mp4 adıyla bu klasöre koy.")

model = YOLO("yolov8n.pt")
counts = Counter()

for r in model.predict(path, save=True, conf=0.4, stream=True):
    for c in r.boxes.cls:
        counts[model.names[int(c)]] += 1

print("Tespit edilen nesneler (toplam kare bazında):")
for name, n in counts.most_common():
    print(f"  {name}: {n}")
print("İşaretli video: runs/detect/ klasörünün altında.")
