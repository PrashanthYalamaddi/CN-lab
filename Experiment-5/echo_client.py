import socket

HOST = "127.0.0.1"
PORT = 12345

with socket.create_connection((HOST, PORT)) as client:
    print(f"Connected to echo server at {HOST}:{PORT}")
    with client.makefile("rb") as reader:
        while True:
            try:
                message = input("Message: ")
            except EOFError:
                break
            frame = (message + "\n").encode("utf-8")
            client.sendall(frame)
            response = reader.readline()
            if not response.endswith(b"\n"):
                print("Server closed the connection.")
                break
            print("Echo:", response[:-1].decode("utf-8"))
            if message.lower() == "exit":
                break

print("Echo client disconnected.")
