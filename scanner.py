import socket
import sys

def scan(host, ports):
    print(f"Scanning {host}...")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((host, port)) == 0:
            print(f"[OPEN] Port {port}")
        s.close()

if __name__ == "__main__":
    target = sys.argv[1]
    scan(target, range(1, 1025))