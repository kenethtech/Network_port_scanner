import socket
import time

def main():
    target_host = "scanme.nmap.org"
    print(f"Scanning {target_host} for open ports...")

    start_time = time.time()

    for port in range(20, 85):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = sock.connect_ex((target_host, port))
        if result == 0:
            print(f"Port {port} is open")
        sock.close()
    
    print(f"Scanning completed in {time.time() - start_time:.2f} seconds")


if __name__ == "__main__":
    main()
