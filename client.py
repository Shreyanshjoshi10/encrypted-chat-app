import socket
import threading
from cryptography.fernet import Fernet

key = b'YOUR_GENERATED_KEY_HERE'
cipher = Fernet(key)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5555))

def receive():
    while True:
        try:
            message = client.recv(1024)
            print("Friend:", cipher.decrypt(message).decode())
        except:
            break

def write():
    while True:
        msg = input("")
        encrypted = cipher.encrypt(msg.encode())
        client.send(encrypted)

threading.Thread(target=receive).start()
threading.Thread(target=write).start()