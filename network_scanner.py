import os
import socket
from scapy.all import ARP, Ether, srp

def ping(host):
    print(f"Pinging {host}...")
    response = os.system(f"ping -c 1 {host} > /dev/null 2>&1")
    return response == 0

def get_mac_address(ip):
    # Send ARP request to get MAC address of IP
    arp_request = ARP(pdst=ip)
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request
    answered_list = srp(arp_request_broadcast, timeout=2, verbose=False)[0]

    if answered_list:
        return answered_list[0][1].hwsrc
    else:
        return "MAC not found"

def scan_network(base_ip, start=1, end=254):
    live_hosts = []
    for i in range(start, end + 1):
        ip = f"{base_ip}.{i}"
        if ping(ip):
            try:
                hostname = socket.gethostbyaddr(ip)[0]
            except socket.herror:
                hostname = "Unknown"
            mac = get_mac_address(ip)
            print(f"{ip} - Hostname: {hostname} - MAC: {mac}")
            live_hosts.append({'ip': ip, 'hostname': hostname, 'mac': mac})
        else:
            print(f"{ip} did not respond.")
    return live_hosts

if __name__ == "__main__":
    subnet = "192.168.0"  # change this to your subnet
    print(f"Starting network scan on {subnet}.1 to {subnet}.254\n")
    active_devices = scan_network(subnet)

    print("\nSummary of active devices:")
    if active_devices:
        for device in active_devices:
            print(f"IP: {device['ip']}, Hostname: {device['hostname']}, MAC: {device['mac']}")
    else:
        print("No active devices found.")
