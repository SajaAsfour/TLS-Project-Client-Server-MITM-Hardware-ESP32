#!/usr/bin/env python3

import socket
import ssl
import sys
import pprint

hostname = sys.argv[1]
port = 4433
cadir = './client-certs'

# Set up the TLS context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.load_verify_locations(capath=cadir)
context.verify_mode = ssl.CERT_REQUIRED
context.check_hostname = True

# Create TCP connection
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((hostname, port))
print(f"TCP connection established to {hostname}:{port}")
input("After making TCP connection. Press any key to continue ...")

# Add the TLS
ssock = context.wrap_socket(sock, server_hostname=hostname,
                            do_handshake_on_connect=False)
ssock.do_handshake()   # Start the handshake

print("\n=== TLS Connection Information ===")
print("=== Cipher used: {}".format(ssock.cipher()))
print("=== Server hostname: {}".format(ssock.server_hostname))
print("=== TLS Version: {}".format(ssock.version()))

print("\n=== Server certificate:")
pprint.pprint(ssock.getpeercert())

print("\n=== Certificate Issuer:")
cert = ssock.getpeercert()
if cert:
    print(f"Issued by: {dict(x[0] for x in cert['issuer'])}")
    print(f"Issued to: {dict(x[0] for x in cert['subject'])}")
    print(f"Valid from: {cert['notBefore']}")
    print(f"Valid until: {cert['notAfter']}")

input("\nAfter TLS handshake. Press any key to continue ...")

# Close the TLS Connection
ssock.shutdown(socket.SHUT_RDWR)
ssock.close()
print("Connection closed")
