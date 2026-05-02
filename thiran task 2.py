import socket

def scan_port(target, port):
    try:
        s = socket.socket()
        s.settimeout(1)
        s.connect((target, port))
        
        try:
            banner = s.recv(1024).decode().strip()
        except:
            banner = "No banner"

        print(f"[OPEN] Port {port} | Service Info: {banner}")
        s.close()
        return (port, banner)
    except:
        return None


target = input("Enter target IP or domain: ")

print(f"\nScanning target: {target}\n")

open_ports = []

for port in range(20, 1025):   # Common ports
    result = scan_port(target, port)
    if result:
        open_ports.append(result)

print("\nScan Complete!")