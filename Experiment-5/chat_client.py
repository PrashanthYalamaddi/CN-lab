import socket

HOST = "127.0.0.1"
PORT = 12346

with socket.create_connection((HOST, PORT)) as client:
    print(f"Connected to chat server at {HOST}:{PORT}")
    with client.makefile("rb") as reader:
        while True:
            try:
                message = input("Client: ")
            except EOFError:
                break
            client.sendall((message + "\n").encode("utf-8"))
            if message.lower() == "exit":
                break
            frame = reader.readline()
            if not frame.endswith(b"\n"):
                print("Server closed the connection.")
                break
            reply = frame[:-1].decode("utf-8")
            print("Server:", reply)
            if reply.lower() == "exit":
                break

print("Chat client disconnected.")
