import asyncio
import struct

from bleak import BleakScanner, BleakClient

MOTION_CHAR = "64a7000c-f691-4b93-a6f4-0968f5b648f8"


async def main():

    print("Searching for Kano Wand...")

    device = None

    while device is None:
        device = await BleakScanner.find_device_by_filter(
            lambda d, ad:
                d.name and "Kano-Wand" in d.name,
            timeout=5
        )

    print("Found", device.name)

    async with BleakClient(device) as client:

        print("Connected!")
        print()
        print("Receiving MOTION packets...")
        print("Move the wand in different directions.")
        print()

        def callback(_, data):

            print("--------------------------------")

            print("Length:", len(data))

            print("Bytes :", list(data))

            # Try several common formats
            for fmt in [
                "<hhhh",
                "<hhhhhh",
                "<hhhhhhhh",
                "<ffffff",
            ]:

                try:
                    values = struct.unpack(fmt, data)

                    print(fmt, values)

                except Exception:
                    pass

        await client.start_notify(
            MOTION_CHAR,
            callback
        )

        while True:
            await asyncio.sleep(1)


asyncio.run(main())