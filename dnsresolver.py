import argparse
import socket
import sys

def resolve_hostname(hostname: str) -> str:
    address = socket.gethostbyname(hostname)
    return address             


def tcp_connection(address: str, port: int) -> bool:
    with socket.create_connection((address, port), timeout=3 ):
        return True

def main(argv=None)-> int:

    parser = argparse.ArgumentParser(
        description="Network Diagnostic Tool"
    )   
    parser.add_argument("domain", help="Enter the domain of the website")
    parser.add_argument("-p", "--port", type=int, default=443, help="Enter the port number")
    args = parser.parse_args(argv)
    hostname = args.domain.strip()
    port = args.port
    

    if hostname == "":
        parser.error("Enter a Hostname")

    if port < 1 or port > 65535:
        parser.error("The valid range is 1-65535")
    
    print(f"Hostname: {hostname}")
    print(f"Port: {port}")

    try:
        address = resolve_hostname(hostname)
        print("DNS resolution: SUCCESS")
        print(f"IPv4: {address}")

    except socket.gaierror:
        print("Could not resolve hostname.")
        return 1
    
    try:
        tcp_connection(address, port)
        print("TCP connection: SUCCESS")
        
        
    except TimeoutError: 
        print("Process timed out")
        return 1
    except ConnectionRefusedError:
        print("Connection was refused")
        return 1
    except OSError as e:
        print(f"Network error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
        
    
    

    

    

    


            
