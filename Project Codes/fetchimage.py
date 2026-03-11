#!/usr/bin/env python3

import socket
import ssl
import sys

hostname = "httpbin.org"
image_path = "/image/jpeg"
port = 443
cadir = '/etc/ssl/certs'

# Set up TLS context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.load_verify_locations(capath=cadir)
context.verify_mode = ssl.CERT_REQUIRED
context.check_hostname = True

# Create connection
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((hostname, port))

ssock = context.wrap_socket(sock, server_hostname=hostname,
                            do_handshake_on_connect=False)
ssock.do_handshake()
print(f"Connected to {hostname} via TLS")

# Send HTTP Request for image
request = f"GET {image_path} HTTP/1.0\r\nHost: {hostname}\r\n\r\n"
print(f"Requesting: {image_path}")
ssock.sendall(request.encode('utf-8'))

# Read response
response = b""
chunk = ssock.recv(4096)
while chunk:
    response += chunk
    chunk = ssock.recv(4096)

# Parse headers and body
header_end = response.find(b"\r\n\r\n")
headers = response[:header_end].decode('utf-8')
body = response[header_end+4:]

print("\nResponse Headers:")
print(headers)
print(f"\nImage data size: {len(body)} bytes")

# Save image to file
if image_path.endswith("jpeg"):
    filename = "downloaded_image.jpg"
else:
    filename = "downloaded_image.png"

with open(filename, 'wb') as f:
    f.write(body)
print(f"Image saved to {filename}")

ssock.close()
