import asyncio

from wand import KanoWand
from motion import motion


async def main():

    wand = KanoWand()

    await wand.connect()
    await wand.start()

    print("Reading motion...")
    
    while True:

        print(
            "X:",
            motion.gx,
            "Y:",
            motion.gy,
            "Z:",
            motion.gz,
            "Packets:",
            motion.packets
        )

        await asyncio.sleep(0.1)


asyncio.run(main())