import socket


def connect():
    Mysocket = socket.socket()
    Mysocket.bind(("192.168.153.128", 8080))
    print('Listening...')
    Mysocket.listen(1)
    connection, address = Mysocket.accept()
    print('Connection established :)')

    while True:
        command = input('Shell> : ')
        if "terminate" in command:
            connection.send('terminate'.encode("utf-8"))
            connection.close()
            break
        else:
            connection.send(command.encode("utf-8"))
            print(connection.recv(1024).decode())


def main():
    connect()


main()
