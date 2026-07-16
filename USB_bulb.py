import serial
import time 

relay=serial.Serial('COM3', 9600)

time.sleep(2)

while True:
    choice = input("Enter ON or OFF (or EXIT):")

if choice.upper() == "ON":
    relay.write(b'1')
    print("USB Bulb is ON")
elif choice.upper() == "OFF":
    relay.write(b'0')
    print("USB Bulb is OFF")
elif choice.upper() == "EXIT":
    break
else:
    print("Invalid Input")
