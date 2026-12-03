import socket

def check_port(host, port):
    # Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Set a timeout so the script doesn't hang on filtered/unresponsive ports
    sock.settimeout(2)

    try:
        # connect_ex returns 0 if the connection succeeds (port is open)
        result = sock.connect_ex((host, port))
        if result == 0:
            return True
        else:
            return False
    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{host}'.")
        return None
    except socket.error as err:
        print(f"Socket error: {err}")
        return None
    finally:
        sock.close()


def main():
    print("--- Port Status Checker ---")
    host = input("Enter target host or IP (press Enter for 127.0.0.1): ").strip()
    if not host:
        host = "127.0.0.1"

    try:
        port = int(input("Enter port number to check (1-65535): ").strip())
        if not (1 <= port <= 65535):
            print("Error: Port number must be between 1 and 65535.")
            return
    except ValueError:
        print("Error: Please enter a valid integer for the port number.")
        return

    print(f"\nScanning {host} on port {port}...")
    is_open = check_port(host, port)

    if is_open is True:
        print(f"Status: Port {port} on {host} is OPEN.")
    elif is_open is False:
        print(f"Status: Port {port} on {host} is CLOSED (or filtered).")


if __name__ == "__main__":
    main()
