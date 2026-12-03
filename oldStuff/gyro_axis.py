import asyncio
import json
import struct
import time
from bleak import BleakScanner, BleakClient

MOTION_CHAR = "64a7000c-f691-4b93-a6f4-0968f5b648f8"

samples = []


async def main():
    print("Searching for Kano Wand...")

    device = None
    while device is None:
        device = await BleakScanner.find_device_by_filter(
            lambda d, ad: d.name and "Kano-Wand" in d.name,
            timeout=5,
        )

    print("Found", device.name)

    async with BleakClient(device) as client:

        print("Connected!")
        print()

        print("Tests:")
        print("1. Still")
        print("2. Yaw")
        print("3. Pitch")
        print("4. Roll")
        print()

        current_test = None

        def callback(_, data):
            if len(data) != 18:
                return

            vals = struct.unpack("<9h", data)

            samples.append({
                "time": time.time(),
                "test": current_test,
                "gyro": list(vals[:3]),
                "accel": list(vals[3:6]),
                "mag": list(vals[6:9]),
            })

        await client.start_notify(MOTION_CHAR, callback)

        tests = [
            ("still", 5),
            ("yaw", 5),
            ("pitch", 5),
            ("roll", 5),
        ]

        for name, seconds in tests:

            input(f"\nPress ENTER for {name}...")

            current_test = name

            print(f"Recording {name} ({seconds}s)...")

            await asyncio.sleep(seconds)

            current_test = None

            print("Done.")

        await client.stop_notify(MOTION_CHAR)

    with open("gyro_axes.json", "w") as f:
        json.dump(samples, f, indent=2)

    print()
    print(f"Saved {len(samples)} samples to gyro_axes.json")


asyncio.run(main())