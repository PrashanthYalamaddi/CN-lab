import socket

HOST = "127.0.0.1"
PORT = 12345

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Echo server listening at {HOST}:{PORT}")
    conn, address = server.accept()

    with conn, conn.makefile("rb") as reader:
        print("Connected by:", address)
        while frame := reader.readline():
            if not frame.endswith(b"\n"):
                break
            message = frame[:-1].decode("utf-8")
            print("Client:", message)
            conn.sendall(frame)
            if message.lower() == "exit":
                break

print("Echo server closed.")
