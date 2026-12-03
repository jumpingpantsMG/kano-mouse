import asyncio
from bleak import BleakClient

ADDRESS = "FF3B0FCC-C96D-A99C-3A46-619D6C3237E7"

async def main():
    async with BleakClient(ADDRESS) as client:
        print("Connected!")

        for service in client.services:
            for char in service.characteristics:
                if "notify" in char.properties:
                    print("Listening:", char.uuid)

                    async def handler(sender, data):
                        print(sender.uuid, list(data))

                    await client.start_notify(char.uuid, handler)

        print("Move the wand...")
        await asyncio.sleep(30)

asyncio.run(main())
