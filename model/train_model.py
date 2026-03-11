import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
import tensorflow as tf
from utils.preprocessing import generate_synthetic_data
from model.cnn_model import build_cnn

# Generate synthetic data
X, y = generate_synthetic_data(samples=2000)

# Reshape for CNN
X = X.reshape(X.shape[0], X.shape[1], 1)

num_classes = 4

model = build_cnn(input_shape=(X.shape[1], 1), num_classes=num_classes)

model.fit(
    X,
    y,
    epochs=10,
    batch_size=32,
    validation_split=0.2
)

# Save model in model folder
model_path = os.path.join(os.path.dirname(__file__), "cnn_model.h5")
model.save(model_path)

print(f"Model saved at: {model_path}")
