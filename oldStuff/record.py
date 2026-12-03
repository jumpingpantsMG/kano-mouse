import asyncio
from bleak import BleakScanner, BleakClient

TARGET = "64a7000a-f691-4b93-a6f4-0968f5b648f8"

def handler(_, data):
    print(",".join(str(x) for x in data))

async def main():
    print("Scanning...")

    devices = await BleakScanner.discover(timeout=20)

    device = None
    for d in devices:
        print(d)
        if d.name and "Kano" in d.name:
            device = d
            break
    if device is None:
        print("No wand found.")
        return

    async with BleakClient(device) as client:
        print("Connected.")
        await client.start_notify(TARGET, handler)

        print("Keep the wand perfectly still for 10 seconds.")
        await asyncio.sleep(10)

        print("Now slowly rotate LEFT/RIGHT for 10 seconds.")
        await asyncio.sleep(10)

        print("Now rotate UP/DOWN for 10 seconds.")
        await asyncio.sleep(10)

        print("Now flick it quickly a few times.")
        await asyncio.sleep(10)

asyncio.run(main())
