#!/usr/bin/env python3

import socket
import ssl
import sys

hostname = sys.argv[1]
port = 443
cadir = '/etc/ssl/certs'

context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.load_verify_locations(capath=cadir)
context.verify_mode = ssl.CERT_REQUIRED
context.check_hostname = True

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((hostname, port))

ssock = context.wrap_socket(
    sock,
    server_hostname=hostname,
    do_handshake_on_connect=False
)

ssock.do_handshake()

cert = ssock.getpeercert()
issuer = dict(x[0] for x in cert['issuer'])

print("\nServer certificate issued by:")
print(f"Organization: {issuer.get('organizationName', 'N/A')}")
print(f"Common Name: {issuer.get('commonName', 'N/A')}")

ssock.close()
