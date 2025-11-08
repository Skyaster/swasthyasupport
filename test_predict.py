from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.vgg16 import preprocess_input
import numpy as np
import sys
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'VGG16_pneumonia_epoch_5.h5')

if not os.path.exists(MODEL_PATH):
    print(f"Model not found at {MODEL_PATH}")
    sys.exit(1)

model = load_model(MODEL_PATH)
print('Loaded model. Output shape:', getattr(model, 'output_shape', 'unknown'))
try:
    model.summary()
except Exception:
    pass

if len(sys.argv) < 2:
    print('Usage: python test_predict.py <image_path>')
    sys.exit(1)

img_path = sys.argv[1]
if not os.path.exists(img_path):
    print('Image not found:', img_path)
    sys.exit(1)

img = load_img(img_path, target_size=(224,224))
arr = img_to_array(img)
arr = np.expand_dims(arr, axis=0)
arr = preprocess_input(arr)
print('Input shape, dtype, min/max/mean:', arr.shape, arr.dtype, float(arr.min()), float(arr.max()), float(arr.mean()))

preds = model.predict(arr)
print('Raw predictions:', preds)

pred_label = 'Unknown'
try:
    p = np.array(preds)
    if p.ndim == 2 and p.shape[1] == 2:
        cls = int(np.argmax(p, axis=1)[0])
        pred_label = {0:'Normal',1:'Pneumonia'}.get(cls,'Unknown')
    elif p.ndim == 2 and p.shape[1] == 1:
        prob = float(p[0][0])
        pred_label = 'Pneumonia' if prob >= 0.5 else 'Normal'
    elif p.ndim ==1:
        if p.size == 2:
            cls = int(np.argmax(p))
            pred_label = {0:'Normal',1:'Pneumonia'}.get(cls,'Unknown')
        elif p.size ==1:
            prob = float(p[0])
            pred_label = 'Pneumonia' if prob >= 0.5 else 'Normal'
except Exception as e:
    print('Error interpreting predictions:', e)

print('Interpreted label:', pred_label)
