import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import tensorflow as tf

from utils.packet_capture import start_sniffing, packet_to_features
from utils.alert_system import trigger_alert
from scapy.all import IP


model_path = os.path.join("model", "cnn_model.h5")

model = tf.keras.models.load_model(model_path)


def process_packet(packet):


    if not packet.haslayer(IP):
        return

    features = packet_to_features(packet).reshape(1, -1, 1)

    prediction = np.argmax(model.predict(features, verbose=0), axis=1)[0]

    if prediction != 0:

        attack_map = {
            1: "DoS",
            2: "Brute Force",
            3: "Botnet"
        }

        trigger_alert({
            "src_ip": packet[IP].src,
            "type": attack_map.get(prediction, "Unknown")
        })

if __name__ == "__main__":

    print("Starting Real-Time NIDS...")

    start_sniffing(process_packet)
