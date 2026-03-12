from scapy.all import IP, TCP, sr1, send
import random
import threading

results = {}

def scan_port(target_ip, port):
    print(f"[*] Scanning {target_ip}:{port}")

    src_port = random.randint(1024, 65535)

    packet = IP(dst=target_ip) / TCP(sport=src_port, dport=port, flags="S")

    response = sr1(packet, timeout=2, verbose=0)

    if response is None:
        results[port] = "Filtered / No Response"

    elif response.haslayer(TCP):

        if response[TCP].flags == 0x12:
            send(IP(dst=target_ip) /
                 TCP(sport=src_port, dport=port, flags="R"),
                 verbose=0)

            results[port] = "Open"

        elif response[TCP].flags == 0x14:
            results[port] = "Closed"

    else:
        results[port] = "Unknown"


def syn_scan(target_ip, ports):

    threads = []

    for port in ports:
        thread = threading.Thread(target=scan_port, args=(target_ip, port))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return results
