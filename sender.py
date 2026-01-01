import socket
import random
import time

s = socket.socket()
s.bind(("localhost", 1450))
s.listen(1)
print("Waiting for connection...")
c, adr = s.accept()
print("Connected to:", adr)

n = int(input("Enter the number of frames: "))
N = int(input("Enter the size of the window: "))

seq = 1
frame = 1
timer = 5

try:
    # Send initial frames
    for i in range(N):
        if frame > n:
            break
        print('Frame sent ->', frame)
        c.send(str(frame).encode())
        frame += 1
        time.sleep(1)

    # Sliding window logic
    while seq <= n:
        t = random.randint(1, 7)
        msg = c.recv(2).decode()
        if not msg:
            break

        msg = int(msg)
        if msg != seq:
            continue

        if timer > t:
            print("Acknowledgment received for Frame", seq)
            seq += 1
            if frame <= n:
                print('Frame sent ->', frame)
                c.send(str(frame).encode())
                frame += 1
            time.sleep(1)
        else:
            print('Acknowledgment not received (Timeout)')
            frame = seq
            for i in range(N):
                if frame > n:
                    break
                print('Resending Frame ->', frame)
                c.send(str(frame).encode())
                frame += 1
                time.sleep(1)

except ConnectionResetError:
    print("Connection lost. Receiver closed the connection unexpectedly.")
finally:
    c.close()
    s.close()
