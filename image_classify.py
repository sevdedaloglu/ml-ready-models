"""Görüntü işleme: sınıflandırma (TensorFlow/Keras, MobileNetV2 - ImageNet)."""
import sys
import os
import numpy as np
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
from tensorflow.keras.utils import load_img, img_to_array

path = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
if not os.path.exists(path):
    sys.exit(f"'{path}' bulunamadı. Net bir nesne fotoğrafını bu klasöre test.jpg adıyla koy.")

model = MobileNetV2(weights="imagenet")

img = load_img(path, target_size=(224, 224))
x = preprocess_input(np.expand_dims(img_to_array(img), axis=0))

preds = decode_predictions(model.predict(x), top=3)[0]
for _, label, score in preds:
    print(f"{label}: {score:.2f}")
