import asyncio
from bleak import BleakScanner, BleakClient

async def notification_handler(characteristic, data):
    print(f"{characteristic.uuid}: {data.hex()}")

async def main():
    print("Scanning...")

    devices = await BleakScanner.discover(timeout=10)

    wand = None
    for d in devices:
        if d.name and "Kano" in d.name:
            wand = d
            break

    if wand is None:
        print("Kano wand not found.")
        return

    async with BleakClient(wand) as client:
        print("Connected!")

        for service in client.services:
            for char in service.characteristics:
                if "notify" in char.properties:
                    try:
                        await client.start_notify(char.uuid, notification_handler)
                        print("Subscribed:", char.uuid)
                    except Exception as e:
                        print("Couldn't subscribe:", char.uuid, e)

        print("\nMove the wand around for 30 seconds...")
        await asyncio.sleep(30)

asyncio.run(main())
