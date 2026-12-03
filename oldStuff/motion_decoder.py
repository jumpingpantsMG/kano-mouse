import asyncio
import struct
from bleak import BleakScanner, BleakClient

MOTION_CHAR = "64a7000c-f691-4b93-a6f4-0968f5b648f8"


async def main():

    print("Searching for Kano Wand...")

    device = None

    while device is None:
        device = await BleakScanner.find_device_by_filter(
            lambda d, ad: d.name and "Kano-Wand" in d.name,
            timeout=5,
        )

    print("Found:", device.name)

    client = BleakClient(device)

    print("Connecting...")
    await client.connect(timeout=30)
    print("Connected!\n")

    print("Each line is:")
    print("V1  V2  V3  V4  V5  V6  V7  V8  V9")
    print()

    def callback(_, data):

        if len(data) != 18:
            print("Unexpected packet:", len(data))
            return

        vals = struct.unpack("<9h", data)

        print(
            f"{vals[0]:6} "
            f"{vals[1]:6} "
            f"{vals[2]:6} | "
            f"{vals[3]:6} "
            f"{vals[4]:6} "
            f"{vals[5]:6} | "
            f"{vals[6]:6} "
            f"{vals[7]:6} "
            f"{vals[8]:6}"
        )

    await client.start_notify(MOTION_CHAR, callback)

    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())