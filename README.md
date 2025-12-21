# Intruder? Not On My Watch: A Python IDS

## Project Overview
This project is a simple Python-based Intrusion Detection System (IDS) created for a Security Automation course. The goal of the project is to demonstrate how automation can be used to detect suspicious network behavior, such as repeated connection attempts that may indicate port scanning activity.

Rather than analyzing live network traffic, this IDS simulates connection attempts to focus on detection logic, automation, and alerting concepts. This approach allows for a clear demonstration of how intrusion detection works without requiring complex network configurations.

## Project Features
- Simulates incoming connection attempts from multiple IP addresses
- Tracks repeated attempts from the same IP
- Triggers an alert when a predefined threshold is exceeded
- Displays clear informational and alert messages in the terminal
- Demonstrates basic intrusion detection and security automation principles

## How It Works
The IDS monitors simulated connection attempts and counts how many times each IP address attempts to connect. If an IP address exceeds a defined threshold, the system flags the activity as suspicious and generates an alert indicating potential port scanning behavior.

This logic mirrors how basic intrusion detection systems identify abnormal patterns in network traffic.

## Requirements
- Python 3.14.2
- Windows, macOS, or Linux
- Command-line interface (Command Prompt, PowerShell, or Terminal)

## How to Run the Project
1. Clone the repository or download the files.
2. Open a terminal or command prompt.
3. Navigate to the project directory:
4. Run the IDS script:
5. Observe the output in the terminal, including alerts for suspicious activity.

## Screenshot
A screenshot demonstrating the IDS running and triggering alerts are included in the `ids_running.png` folder.

## Disclaimer
This project is intended for educational purposes only. It simulates intrusion detection logic and does not monitor real network traffic.


