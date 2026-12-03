import asyncio
import json
import struct
import time
from bleak import BleakScanner, BleakClient

MOTION_CHAR = "64a7000c-f691-4b93-a6f4-0968f5b648f8"

tests = [
    "yaw",
    "pitch",
    "roll",
    "swing_lr",
    "swing_fb",
    "quick_flick"
]

results = {}


async def main():

    print("Searching for Kano Wand...")

    device = None

    while device is None:
        device = await BleakScanner.find_device_by_filter(
            lambda d, ad: d.name and "Kano-Wand" in d.name,
            timeout=5
        )

    print("Found", device.name)

    client = BleakClient(device)

    print("Connecting...")
    await client.connect(timeout=30)
    print("Connected!")

    current_packets = []

    def callback(_, data):
        if len(data) != 18:
            return

        vals = struct.unpack("<9h", data)

        current_packets.append({
            "time": time.time(),
            "values": list(vals)
        })

    await client.start_notify(MOTION_CHAR, callback)

    print()

    for test in tests:

        input(f"\nPress ENTER to begin '{test}'...")

        current_packets.clear()

        print("Recording...")
        await asyncio.sleep(5)

        results[test] = current_packets.copy()

        print(f"Captured {len(current_packets)} packets.")

    await client.stop_notify(MOTION_CHAR)

    with open("gyro_data.json", "w") as f:
        json.dump(results, f, indent=4)

    print()
    print("Saved to gyro_data.json")

    await client.disconnect()


asyncio.run(main())