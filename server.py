from os import popen, system, uname
import socket

sock = socket.socket()
try:
    sock.bind((socket.gethostbyname(socket.gethostname()), 9090))
except:
    raise SystemExit

sock.listen(1)
print('Wait for connection...')

while True:

    try:
        conn, addr = sock.accept()
    except KeyboardInterrupt:
        print('Connected with', addr)
        raise SystemExit

    data = ((conn.recv(1024)).decode()).split()

    if not data:
        conn.close()

    else:
        if data[0] in ['>', '->']:
            if data[1] in ['/i', '/I']:
                result = "".join([str(x) + ' ' for x in uname()])
            elif data[1] in ['/c', '/C']:
                try:
                    with open(data[2]) as file:
                        result = file.read()
                except IndexError:
                    result = "Error: name is False"

            else:
                result = "".join([x for x in popen(" ".join(data[1:]))])
            conn.send(result.encode())

        elif data[0] in ['<', '<-']:
            system(" ".join(data[1:]))