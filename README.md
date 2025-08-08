# Network Scanner Tool

## Project Description
A Python-based network scanner developed to identify active devices on a local subnet by sending ping requests and retrieving hostnames and MAC addresses. Built to run on Kali Linux, leveraging Python's `scapy` library and socket programming, this tool is designed for network discovery and cybersecurity learning.

## Features
- Scans local network IP range to detect live hosts.
- Resolves hostnames using reverse DNS lookup.
- Retrieves MAC addresses using ARP requests (requires root privileges).
- Works on Kali Linux with Python 3 and `scapy`.
- Outputs results in a user-friendly format listing IPs, hostnames, and MAC addresses.

## Prerequisites
- Python 3 installed.
- `scapy` library installed (`sudo pip3 install scapy`).
- Run script with root privileges (`sudo python3 network_scanner.py`).

## How to Use
1. Clone or download this repository.
2. Open terminal in the project directory.
3. Run the script with:
4. View the output listing active devices on your network along with their IP addresses, hostnames, and MAC addresses.

## What I Learned
- Network scanning fundamentals and ICMP protocol usage.
- Packet crafting and ARP requests with `scapy`.
- Handling network operations in Linux requiring root permissions.
- Python scripting applied to cybersecurity.

## Possible Enhancements
- Implement multi-threading to speed scanning of large subnets.
- Add a GUI for easier user interaction.
- Export scan results to CSV or JSON for further analysis.
