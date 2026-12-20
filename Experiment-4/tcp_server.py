import hashlib
import socket
from pathlib import Path

address = ("192.168.1.7", 5050)
target = Path("received_note.txt")
limit = 1024 * 1024  # 1 MiB per office note


def receive(conn):
    conn.settimeout(10)
    with conn.makefile("rb") as reader:
        header = reader.read(40)
        if len(header) != 40:
            raise ValueError("Incomplete header")
        size = int.from_bytes(header[:8], "big")
        if size > limit:
            raise ValueError("Note exceeds 1 MiB")
        data = reader.read(size)
        if len(data) != size or reader.read(1):
            raise ValueError("Incorrect byte count")
        if hashlib.sha256(data).digest() != header[8:]:
            raise ValueError("Checksum mismatch")

    # Replace the destination only after verifying the data.
    temp = target.with_suffix(".part")
    temp.write_bytes(data)
    temp.replace(target)
    print(f"Saved {target.name} ({size} bytes)")
    print("SHA-256 verified.")
    conn.sendall(b"OK\n")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(address)
    server.listen(1)
    print("Listening on:", address)
    conn, peer = server.accept()
    with conn:
        print("Client:", peer)
        try:
            receive(conn)
        except (OSError, ValueError) as error:
            print("Transfer failed:", error)
