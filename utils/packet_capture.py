from scapy.all import sniff, IP, TCP, UDP
import numpy as np


def packet_to_features(packet):

    proto = 0

    if TCP in packet:
        proto = 6
    elif UDP in packet:
        proto = 17

    length = len(packet)

    src_port = packet.sport if hasattr(packet, "sport") else 0
    dst_port = packet.dport if hasattr(packet, "dport") else 0

    return np.array([proto, length, src_port, dst_port])


def start_sniffing(callback, iface=None):

    sniff(
        prn=lambda pkt: callback(pkt),
        store=False,
        iface=iface
    )
