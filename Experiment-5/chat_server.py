import socket

HOST = "127.0.0.1"
PORT = 12346

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Chat server listening at {HOST}:{PORT}")
    conn, address = server.accept()

    with conn, conn.makefile("rb") as reader:
        print("Client connected:", address)
        while frame := reader.readline():
            if not frame.endswith(b"\n"):
                break
            message = frame[:-1].decode("utf-8")
            print("Client:", message)
            if message.lower() == "exit":
                break
            try:
                reply = input("Server: ")
            except EOFError:
                break
            conn.sendall((reply + "\n").encode("utf-8"))
            if reply.lower() == "exit":
                break

print("Chat server closed.")
