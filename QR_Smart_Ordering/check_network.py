import socket

def run_diagnostics(port=5000):
    hostname = socket.gethostname()
    ip_addr = socket.gethostbyname(hostname)
    
    print("--- Network Diagnostic Report ---")
    print(f"1. Laptop Hostname: {hostname}")
    print(f"2. Laptop IP Address: {ip_addr} (This MUST match your QR code)")
    
    # Check if Port 5000 is occupied (meaning your server is running)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)
    result = sock.connect_ex((ip_addr, port))
    
    if result == 0:
        print(f"3. Port {port}: OPEN and listening. (Good!)")
        print(f"\n[ACTION] If your phone still can't connect to http://{ip_addr}:{port}:")
        print("   - Your Windows Firewall is likely blocking the phone.")
        print("   - Your phone and laptop might not be on the SAME Wi-Fi name.")
    else:
        print(f"3. Port {port}: CLOSED. (Bad!)")
        print("\n[ACTION] Your Flask server is not running. Run 'python web_server.py' first.")
    
    sock.close()

if __name__ == "__main__":
    run_diagnostics()