import time
from collections import defaultdict

# Threshold for suspicious activity
ATTEMPT_THRESHOLD = 5

# Dictionary to track IP connection attempts
connection_attempts = defaultdict(int)

def simulate_connection(ip_address):
    """
    Simulates a connection attempt from a given IP address.
    In a real-world IDS, this would be replaced with live traffic data.
    """
    connection_attempts[ip_address] += 1
    print(f"[INFO] Connection attempt from {ip_address}")

    if connection_attempts[ip_address] > ATTEMPT_THRESHOLD:
        alert(ip_address)

def alert(ip_address):
    """
    Generates an alert when suspicious behavior is detected.
    """
    print(f"[ALERT] Possible port scanning detected from {ip_address}!")

def run_ids():
    """
    Runs the IDS simulation by generating sample connection attempts.
    """
    print("IDS running... Monitoring for suspicious activity.\n")

    test_ips = [
        "192.168.1.10",
        "192.168.1.20",
        "192.168.1.10",
        "192.168.1.10",
        "192.168.1.10",
        "192.168.1.10",
        "192.168.1.10"
    ]

    for ip in test_ips:
        simulate_connection(ip)
        time.sleep(1)

if __name__ == "__main__":
    run_ids()
