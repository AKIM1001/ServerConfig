import socket
import platform
from os import popen, system

sock = socket.socket()
try:
    sock.bind(("192.168.100.14", 9090))
except OSError as e:
    print(f"Bind error: {e}")
    raise SystemExit

sock.listen(5)
print("Server started. Wait for connection...")

while True:
    try:
        conn, addr = sock.accept()
        print("Connected with", addr)
    except KeyboardInterrupt:
        print("\nServer stopped")
        break

    try:
        data = conn.recv(1024).decode().split()
        if not data:
            conn.close()
            continue

        if data[0] in ['>', '->']:
            if len(data) > 1 and data[1] in ['/i', '/I']:
                result = " ".join(platform.uname())
            elif len(data) > 2 and data[1] in ['/c', '/C']:
                try:
                    with open(data[2]) as file:
                        result = file.read()
                except (IndexError, FileNotFoundError):
                    result = "Error: file not found"
            else:
                result = popen(" ".join(data[1:])).read()

            conn.sendall(result.encode())

        elif data[0] in ['<', '<-']:
            system(" ".join(data[1:]))

    except Exception as e:
        print(f"Error handling client {addr}: {e}")

    conn.close()
