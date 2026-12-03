"""
Kano Wand BLE handler for V3
"""

import asyncio
import time
from bleak import BleakScanner, BleakClient

from motion import motion


QUATERNION_CHAR = "64a70002-f691-4b93-a6f4-0968f5b648f8"
BUTTON_CHAR = "64a7000d-f691-4b93-a6f4-0968f5b648f8"


class KanoWand:

    def __init__(self):
        self.client = None


    async def connect(self):

        print("Searching for Kano Wand...")

        device = await BleakScanner.find_device_by_filter(
            lambda d, ad:
                d.name and "Kano-Wand" in d.name,
            timeout=10
        )

        if device is None:
            raise Exception("Kano Wand not found")

        print("Found:", device.name)

        self.client = BleakClient(device)

        print("Connecting...")
        await self.client.connect()

        print("Connected!")


    async def start(self):

        await self.client.start_notify(
            QUATERNION_CHAR,
            self.handle_motion
        )

        await self.client.start_notify(
            BUTTON_CHAR,
            self.handle_button
        )

        print("Notifications started")


    def handle_motion(self, sender, data):

        if len(data) < 8:
            return


        # Kano quaternion packet
        y = int.from_bytes(
            data[0:2],
            "little",
            signed=True
        )

        x = int.from_bytes(
            data[2:4],
            "little",
            signed=True
        )

        w = int.from_bytes(
            data[4:6],
            "little",
            signed=True
        )

        z = int.from_bytes(
            data[6:8],
            "little",
            signed=True
        )


        motion.gx = x
        motion.gy = y
        motion.gz = z

        motion.packets += 1
        motion.last_packet = time.perf_counter()



    def handle_button(self, sender, data):

        if len(data):
            motion.button = data[0] == 1