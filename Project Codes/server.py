#!/usr/bin/env python3
# server_san.py

import socket
import ssl

html = """HTTP/1.1 200 OK\r
Content-Type: text/html\r
\r
<!DOCTYPE html>
<html>
<head><title>Multi-Domain Server</title></head>
<body>
<h1>Welcome to Multi-Domain Server!</h1>
<p>This server supports multiple hostnames:</p>
<ul>
  <li>SajaYara</li>
  <li>SajaYara.com</li>
  <li>*.SajaYara.com (wildcard)</li>
  <li>www.SajaYara.com</li>
  <li>www.SajaYara2025.com</li>
</ul>
</body>
</html>
"""

SERVER_CERT = './server-certs/server-san.crt'
SERVER_PRIVATE = './server-certs/server-san.key'

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(SERVER_CERT, SERVER_PRIVATE)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('0.0.0.0', 4433))
sock.listen(5)

print("Multi-domain TLS Server listening on port 4433...")
print("Supported hostnames:")
print("  - SajaYara")
print("  - SajaYara.com")
print("  - *.SajaYara.com")
print("  - www.SajaYara.com")
print("  - www.SajaYara2025.com")
print("\nWaiting for connections...\n")

while True:
    newsock, fromaddr = sock.accept()
    try:
        ssock = context.wrap_socket(newsock, server_side=True)
        print(f"TLS connection from {fromaddr} - SNI: {ssock.server_hostname}")

        data = ssock.recv(1024)
        ssock.sendall(html.encode('utf-8'))

        ssock.shutdown(socket.SHUT_RDWR)
        ssock.close()
        print("Connection closed\n")

    except Exception as e:
        print("Error:", e)

