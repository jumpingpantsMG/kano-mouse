import asyncio
import time

from wand import KanoWand
from motion import motion
from filters import process
from mouse import MouseController


async def main():

    wand = KanoWand()
    mouse = MouseController()

    await wand.connect()
    await wand.start()

    print("Kano Mouse V3 started")

    last = time.perf_counter()

    while True:

        dx, dy = process(
            motion.gx,
            motion.gy
        )

        if dx != 0 or dy != 0:
            mouse.move(
                dx,
                dy
            )

        await asyncio.sleep(0.005)


asyncio.run(main())