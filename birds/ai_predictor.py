"""
DexAI - Bird Classification Engine
Uses TensorFlow with MobileNetV2 (transfer learning ready)
"""
import os
import numpy as np
from PIL import Image
from django.conf import settings
import tensorflow as tf

class BirdClassifier:
    def __init__(self):
        self.model = None
        self.class_names = []
        self.img_size = (224, 224)
        self._load_model()
        self._load_classes()

    def _load_model(self):
        model_path = os.path.join(settings.AI_MODEL_PATH, 'bird_model.h5')

        if os.path.exists(model_path):
            self.model = tf.keras.models.load_model(model_path)
        else:
            print("⚠️  Modelo específico no encontrado. Usando MobileNetV2 base (ImageNet)...")
            base_model = tf.keras.applications.MobileNetV2(
                weights='imagenet',
                include_top=True,
                input_shape=(224, 224, 3)
            )
            self.model = base_model

        if hasattr(self.model, 'compile'):
            self.model.compile(optimizer='adam', loss='categorical_crossentropy')

    def _load_classes(self):
        classes_file = str(settings.BIRD_CLASSES_PATH)

        if os.path.exists(classes_file):
            with open(classes_file, 'r', encoding='utf-8') as f:
                self.class_names = [line.strip() for line in f.readlines()]
        else:
            self.class_names = [
                "Águila calva", "Búho", "Colibrí", "Cuervo", "Falcón",
                "Flamenco", "Gaviota", "Gorrión", "Loro", "Paloma",
                "Pato", "Pavo real", "Pelícano", "Pingüino", "Tucán"
            ]

    def preprocess_image(self, image_path):
        img = Image.open(image_path)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        img = img.resize(self.img_size)
        img_array = tf.keras.preprocessing.image.img_to_array(img)
        img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
        img_array = np.expand_dims(img_array, axis=0)
        return img_array

    def predict(self, image_path, top_k=5):
        if self.model is None:
            raise RuntimeError("Modelo no cargado correctamente")

        processed = self.preprocess_image(image_path)
        predictions = self.model.predict(processed, verbose=0)[0]

        top_indices = np.argsort(predictions)[-top_k:][::-1]
        top_scores = predictions[top_indices]

        exp_scores = np.exp(top_scores - np.max(top_scores))
        probabilities = exp_scores / exp_scores.sum()

        results = []
        for idx, prob in zip(top_indices, probabilities):
            class_name = self.class_names[idx] if idx < len(self.class_names) else f"Clase_{idx}"
            results.append({
                'species': class_name,
                'confidence': float(prob),
                'confidence_pct': f"{prob*100:.2f}%"
            })

        return {
            'predicted_species': results[0]['species'],
            'confidence': results[0]['confidence'],
            'top_5': results,
            'all_predictions': {
                self.class_names[i] if i < len(self.class_names) else f"Clase_{i}": float(p)
                for i, p in enumerate(predictions)
            }
        }

_classifier = None

def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = BirdClassifier()
    return _classifier
