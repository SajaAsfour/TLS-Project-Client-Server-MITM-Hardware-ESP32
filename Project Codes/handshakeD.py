#!/usr/bin/env python3

import socket
import ssl
import sys
import pprint

hostname = sys.argv[1]
port = 443
cadir = '/etc/ssl/certs'

# Set up TLS context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.load_verify_locations(capath=cadir)
context.verify_mode = ssl.CERT_REQUIRED
context.check_hostname = True

# Create TCP connection
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((hostname, port))
print(f"Connected to {hostname}:{port}")

# Establish TLS connection
ssock = context.wrap_socket(sock, server_hostname=hostname,
                            do_handshake_on_connect=False)
ssock.do_handshake()
print(f"TLS handshake complete. Cipher: {ssock.cipher()}")

# Send HTTP Request to Server
request = b"GET / HTTP/1.0\r\nHost: " + \
    hostname.encode('utf-8') + b"\r\n\r\n"

print(f"\nSending HTTP Request:\n{request.decode('utf-8')}")
ssock.sendall(request)

# Read HTTP Response from Server
print("\n" + "="*60)
print("HTTP Response:")
print("="*60)

response = ssock.recv(2048)
while response:
    pprint.pprint(response.split(b"\r\n\r\n"))
    response = ssock.recv(2048)

# Close connection
ssock.shutdown(socket.SHUT_RDWR)
ssock.close()
print("\nConnection closed")
