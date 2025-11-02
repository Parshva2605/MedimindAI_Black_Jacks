import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import os
import matplotlib.pyplot as plt

# ✅ Disease labels (must match training order)
disease_labels = [
    'Atelectasis', 'Cardiomegaly', 'Effusion', 'Infiltration', 'Mass',
    'Nodule', 'Pneumonia', 'Pneumothorax', 'Consolidation', 'Edema',
    'Emphysema', 'Fibrosis', 'Pleural Thickening', 'Hernia'
]

# ✅ Function to load and preprocess image
def preprocess_image(img_path, target_size=(224, 224)):
    img = image.load_img(img_path, target_size=target_size, color_mode='rgb')
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0  # Normalize like training
    return img_array

# ✅ Predict diseases with threshold
def predict_diseases(model, img_path, threshold=0.5):
    """
    Predicts chest diseases from an X-ray image using the provided model.
    
    Args:
        model: The loaded TensorFlow model
        img_path: Path to the X-ray image
        threshold: Probability threshold for positive detection (default: 0.5)
    
    Returns:
        Dictionary containing predictions for all diseases and those above threshold
    """
    # Preprocess the image
    img_array = preprocess_image(img_path)
    
    # Make prediction
    preds = model.predict(img_array)[0]
    
    # Create result dictionaries
    all_predictions = {}
    predictions_above_threshold = {}
    
    for i, prob in enumerate(preds):
        disease = disease_labels[i]
        probability = float(prob)
        all_predictions[disease] = probability
        
        if probability >= threshold:
            predictions_above_threshold[disease] = probability
    
    # Sort both dictionaries by probability (highest first)
    all_predictions = dict(sorted(all_predictions.items(), 
                                 key=lambda item: item[1], 
                                 reverse=True))
    
    predictions_above_threshold = dict(sorted(predictions_above_threshold.items(), 
                                             key=lambda item: item[1], 
                                             reverse=True))
    
    return {
        'all_predictions': all_predictions,
        'predictions_above_threshold': predictions_above_threshold
    }
