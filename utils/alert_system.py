import platform
import subprocess


def trigger_alert(packet_info):

    src_ip = packet_info.get("src_ip", "0.0.0.0")
    attack_type = packet_info.get("type", "Unknown")

    print(f"[ALERT] Detected {attack_type} from {src_ip}")

    system = platform.system()

    if system == "Linux":

        subprocess.run([
            "sudo",
            "iptables",
            "-A",
            "INPUT",
            "-s",
            src_ip,
            "-j",
            "DROP"
        ])

    elif system == "Windows":

        cmd = f'netsh advfirewall firewall add rule name="Block Malicious IP" dir=in action=block remoteip={src_ip}'
        subprocess.run(cmd, shell=True)
