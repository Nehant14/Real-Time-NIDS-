import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
import tensorflow as tf
from utils.preprocessing import generate_synthetic_data
from model.ann_model import build_ann

# Generate synthetic data
X, y = generate_synthetic_data(samples=2000)

num_classes = 4

model = build_ann(input_shape=(X.shape[1],), num_classes=num_classes)

model.fit(
    X,
    y,
    epochs=10,
    batch_size=32,
    validation_split=0.2
)

# Save model in model folder
model_path = os.path.join(os.path.dirname(__file__), "ann_model.h5")
model.save(model_path)

print(f"Model saved at: {model_path}")
