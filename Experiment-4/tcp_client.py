import hashlib
import socket
import sys
from pathlib import Path

# Pass the receiving computer's IPv4 address as an argument.
host = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.7"
source = Path("office_note.txt")
data = source.read_bytes()
digest = hashlib.sha256(data).digest()

with socket.create_connection((host, 5050), timeout=10) as sock:
    print("Connected to:", sock.getpeername())
    # Header: 8 bytes for length, then 32 bytes for SHA-256.
    sock.sendall(len(data).to_bytes(8, "big") + digest)
    sock.sendall(data)
    sock.shutdown(socket.SHUT_WR)
    print(f"Sent {source.name} ({len(data)} bytes)")
    with sock.makefile("rb") as reader:
        if reader.readline(64) != b"OK\n":
            raise SystemExit("Transfer was not confirmed.")
    print("Server verified and saved the file.")
