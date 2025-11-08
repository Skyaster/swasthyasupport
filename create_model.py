from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Input
import os

models_dir = os.path.join(os.path.dirname(__file__), 'models')
os.makedirs(models_dir, exist_ok=True)
model_path = os.path.join(models_dir, 'VGG16_pneumonia_epoch_5.h5')

# Small dummy model that accepts 224x224x3 inputs and outputs 2 classes
model = Sequential([
    Input(shape=(224, 224, 3)),
    Conv2D(8, (3, 3), activation='relu'),
    MaxPooling2D(),
    Flatten(),
    Dense(16, activation='relu'),
    Dense(2, activation='softmax')
])

model.save(model_path)
print(f"Dummy pneumonia model saved to: {model_path}")
