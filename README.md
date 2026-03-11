# Real-Time Network Intrusion Detection System (NIDS)

This is a **fully self-contained Real-Time NIDS** using deep learning (CNN) to detect network attacks.  

**Key Features**:
- Works without external datasets (synthetic data generated automatically).
- Detects DoS, Brute Force, and Botnet attacks.
- Real-time packet capture using Scapy.
- Windows/Linux compatible automatic alerts (firewall block).

Notes: Requires Admin privileges for packet capture and firewall rules.

## Installation

```bash
git clone <repo_url>
cd RealTime-NIDS
pip install -r requirements.txt

Train the model :
python model/train_model.py

Real-Time Scanning :
sudo python main.py



