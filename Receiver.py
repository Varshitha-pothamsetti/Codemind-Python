import socket
import time

s = socket.socket()
s.connect(('localhost', 1450))

try:
    while True:
        msg = s.recv(2).decode()
        if not msg:
            break
        print("Received -->", msg)
        s.send(msg.encode())
        time.sleep(1)
except KeyboardInterrupt:
    print("\nReceiver stopped manually.")
finally:
    s.close()
