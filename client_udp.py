import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    while True:
        msg = input("message: ") + '\n'
        client.sendto(msg.encode(), ('127.0.0.1', 4433))
        data, sender = print(client.recvfrom(1024))
        print(sender[0] + ':  ' + data.decode())
        if data.decode() == "exit\n" or msg == "exit\n":
            break 
        client.close()
except Exception as error:
    print("Some error occurred")
    print(error)