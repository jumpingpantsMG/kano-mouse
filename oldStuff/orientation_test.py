import asyncio
from oldStuff.wand import KanoWand

import math
import struct

def orientation_callback(data):
    y, x, w, z = struct.unpack("<hhhh", data)

    # Match Kano's coordinate system
    x = -x
    w = -w

    # Normalize
    length = math.sqrt(x*x + y*y + z*z + w*w)

    x /= length
    y /= length
    z /= length
    w /= length

    # Quaternion → Euler
    yaw = math.degrees(math.atan2(
        2*(w*z + x*y),
        1 - 2*(y*y + z*z)
    ))

    pitch = math.degrees(math.asin(
        max(-1, min(1, 2*(w*y - z*x)))
    ))

    roll = math.degrees(math.atan2(
        2*(w*x + y*z),
        1 - 2*(x*x + y*y)
    ))

    print(
        f"Yaw:{yaw:7.1f}°   "
        f"Pitch:{pitch:7.1f}°   "
        f"Roll:{roll:7.1f}°",
        end="\r"
    )

def button_callback(data):
    pressed = data[0] == 1

    if pressed:
        print("\nBUTTON PRESSED")
    else:
        print("\nBUTTON RELEASED")

async def main():
    wand = KanoWand()

    await wand.connect()

    print("Receiving orientation data...")
    print("Move the wand around. Press Ctrl+C to stop.\n")

    await wand.subscribe_orientation(orientation_callback)
    await wand.subscribe_button(button_callback)

    while True:
        await asyncio.sleep(1)

asyncio.run(main())
