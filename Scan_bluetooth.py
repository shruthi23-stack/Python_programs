import bluetooth

print("Scanning...")

devices = bluetooth.discover_devices(lookup_names=True)

for address, name in devices:
    print(name, "-", address)