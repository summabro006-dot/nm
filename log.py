#1.ip address
import socket

target_ip = input("Enter target IP: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"\nScanning {target_ip} from port {start_port} to {end_port}...\n")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.1)
    result = s.connect_ex((target_ip, port))

    if result == 0:
        print(f"Port {port} ➜ OPEN")
    else:
        print(f"Port {port} ➜ CLOSED")

    s.close()

#2.command logging

import time

log_file = "input_log.txt"

with open(log_file, "w") as f:
    while True:
        user_input = input("Enter command (type 'exit' to stop): ")
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

        if user_input.lower() == "exit":
            print("Stopping log...")
            break

        f.write(f"{timestamp} - {user_input}\n")

print("Log saved successfully!")



#4.otp 

import random
import time
correct_username = "user"
correct_password = "pass123"
otp = str(random.randint(0, 9))
timestamp = int(time.time())
print("Your OTP is:", otp)
username = input("Enter username: ")
password = input("Enter password: ")

if username == correct_username and password == correct_password:
    entered_otp = input("Enter OTP: ")
    if entered_otp == otp and (int(time.time()) - timestamp) <= 10:
        print("Login successful! ")
    else:
        print("Invalid or expired OTP ")
else:
    print("Invalid username/password ")


#5.encryption

def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 'A' if ch.isupper() else 'a'
            result += chr((ord(ch) - ord(base) + shift) % 26 + ord(base))
        else:
            result += ch
    return result

msg = input("Enter the Plain Text:")
shift = int(input("Enter the Key:"))
enc = encrypt(msg, shift)
dec = encrypt(enc, -shift)

print("Original:", msg)
print("Encrypted:", enc)
print("Decrypted:", dec)
