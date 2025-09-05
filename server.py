from os import popen, system, uname
import socket

sock = socket.socket()
try:
    sock.bind(("0.0.0.0", 9090))
except:
    raise SystemExit

sock.listen(1)
print('Wait for connection...')

while True:
    try:
        conn, addr = sock.accept()
        print('Connected with', addr)
    except KeyboardInterrupt:
        print("\nServer stopped")
        break

    data = conn.recv(1024).decode().split()

    if not data:
        conn.close()
        continue

    if data[0] in ['>', '->']:
        if len(data) > 1 and data[1] in ['/i', '/I']:
            result = " ".join(uname())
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

    conn.close()
