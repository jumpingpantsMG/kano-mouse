import asyncio
from bleak import BleakScanner, BleakClient
from pynput.mouse import Controller

mouse = Controller()

QUATERNION_CHAR = "64a70002-f691-4b93-a6f4-0968f5b648f8"

def int16(lo, hi):
    value = lo | (hi << 8)
    if value >= 32768:
        value -= 65536
    return value

def notification_handler(sender, data):
    if len(data) < 8:
        return

    y = int16(data[0], data[1])
    x = -int16(data[2], data[3])
    roll = -int16(data[4], data[5])
    pitch = int16(data[6], data[7])

    print(
        f"X={x:5d}  Y={y:5d}  Pitch={pitch:5d}  Roll={roll:5d}",
        end="\r",
        flush=True,
    )

    dx = int(x / 120)
    dy = int(y / 120)

    if dx or dy:
        mouse.move(dx, -dy)

async def main():
    print("Scanning...")

    devices = await BleakScanner.discover(timeout=10)

    wand = None
    for device in devices:
        if device.name and "Kano-Wand" in device.name:
            wand = device
            break

    if wand is None:
        print("Kano wand not found.")
        return

    print("Connecting to", wand.name)

    async with BleakClient(wand) as client:
        print("Connected!")

        await client.start_notify(
            QUATERNION_CHAR,
            notification_handler
        )

        print("Move the wand!")

        while True:
            await asyncio.sleep(1)

asyncio.run(main())
