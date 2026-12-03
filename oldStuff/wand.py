import asyncio
from bleak import BleakScanner, BleakClient


# Kano Wand UUIDs
QUATERNION_CHAR = "64a70002-f691-4b93-a6f4-0968f5b648f8"
BUTTON_CHAR = "64a7000d-f691-4b93-a6f4-0968f5b648f8"
LED_CHAR = "64a70009-f691-4b93-a6f4-0968f5b648f8"
MOTION_CHAR = "64a7000c-f691-4b93-a6f4-0968f5b648f8"


class KanoWand:
    def __init__(self, name="Kano-Wand"):
        self.name = name
        self.client = None


    async def connect(self):
        print("Searching for Kano Wand...")

        device = None

        while device is None:
            device = await BleakScanner.find_device_by_filter(
                lambda d, ad:
                    d.name is not None and "Kano-Wand" in d.name,
                timeout=5
            )

        print(f"Found {device.name}")
        print("Connecting...")

        self.client = BleakClient(device)

        await self.client.connect(timeout=30)

        print("Connected!")


    async def disconnect(self):
        if self.client:
            await self.client.disconnect()


    async def subscribe_orientation(self, callback):
        await self.client.start_notify(
            QUATERNION_CHAR,
            lambda _, data: callback(data)
        )


    async def subscribe_button(self, callback):
        print("Subscribing to button...")

        async def handler(_, data):
            # Kano button sends:
            # [1] = pressed
            # [0] = released

            if len(data) > 0:
                pressed = data[0] == 1
                await callback(pressed)


        await self.client.start_notify(
            BUTTON_CHAR,
            lambda _, data:
                asyncio.create_task(handler(_, data))
        )


    async def led(self, r, g, b):
        # RGB888 -> RGB565

        rgb565 = (
            ((r & 248) << 8) |
            ((g & 252) << 3) |
            ((b & 248) >> 3)
        )

        packet = bytes([
            1,
            (rgb565 >> 8) & 0xff,
            rgb565 & 0xff
        ])

        await self.client.write_gatt_char(
            LED_CHAR,
            packet,
            response=True
        )
