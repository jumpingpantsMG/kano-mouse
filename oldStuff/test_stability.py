import asyncio
import struct
import math
from oldStuff.wand import KanoWand


def orientation(data):
    y, x, w, z = struct.unpack("<hhhh", data)

    x = -x
    w = -w

    length = math.sqrt(x*x + y*y + z*z + w*w)

    x /= length
    y /= length
    z /= length
    w /= length

    pitch = math.degrees(math.asin(
        max(-1, min(1, 2*(w*y - z*x)))
    ))

    roll = math.degrees(math.atan2(
        2*(w*x + y*z),
        1 - 2*(x*x + y*y)
    ))

    print(
        f"Pitch: {pitch:7.2f}  Roll: {roll:7.2f}",
        end="\r"
    )


async def main():
    wand = KanoWand()

    await wand.connect()

    await wand.subscribe_orientation(orientation)

    while True:
        await asyncio.sleep(1)


asyncio.run(main())
