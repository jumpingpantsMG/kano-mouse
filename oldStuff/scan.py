import asyncio
from bleak import BleakScanner

async def main():
    print("Scanning for 10 seconds...")
    devices = await BleakScanner.discover(timeout=10)

    for device in devices:
        print(device)

asyncio.run(main())
