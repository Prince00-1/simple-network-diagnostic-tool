Network Diagnostics Tool
A Python command-line tool that performs DNS resolution and tests TCP connectivity to a specified host and port.

Features
1) Hostname to IPv4 address resolution
2) TCP connectivity testing
3) Configurable destination port (default: 443)
4) Command-line argument validation
5) Network exception handling
6) Exit codes for success and failure
7) 14 automated tests using unittest and mocking

Requirements
1) Python 3
2) No external dependencies
Usage
python dnsresolver.py example.com
python dnsresolver.py example.com -p 80
python dnsresolver.py --help


Exit Codes
Code	Meaning
0	Successful connection
1	Network failure
2	Invalid command-line arguments

Running Tests
python -m unittest discover -v


Concepts Learned
1) Python socket programming
2) DNS resolution and TCP connectivity
3) Exception handling
4) Command-line interfaces using argparse
5) Unit testing and mocking
6) Git version control
Responsible Use

Use this tool only on systems you own or have permission to test.