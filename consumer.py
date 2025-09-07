import socket

index = 0

while True:

	sock = socket.socket()
	sock.connect(("192.168.100.14", 9090))

	try:
		command = input("$ ").split()
	except KeyboardInterrupt:
		print()
		raise SystemExit

	if command[0] in ['x','X']:
		raise SystemExit

	sock.send(" ".join(command).encode())

	if command[0] in ['>', '->']:
		data = (sock.recv(1024)).decode()
		if command[1] not in ['/c', '/C']:
			print(data)
		else:
			if len(command) > 3:
				if command[3] in ['/n','/N']:
					try:
						with open(command[4],'w') as file:
							file.write(data)
					except IndexError:
						print("Error: name is False")

			else:
				try:
					command[2] = command[2].split('.')
					with open(command[2][0]+str(index)+'.'+command[2][1], 'w') as file:
						file.write(data)
						index += 1
				except IndexError:
					print("Error: name is False")

	sock.close()