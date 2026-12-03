import asyncio

from wand import KanoWand
from motion import motion

from filters import calibrate, process
from mouse import MouseController


mouse = MouseController()


async def main():

    wand = KanoWand()

    await wand.connect()
    await wand.start()
    from filters import calibrate

    print("Point wand at mouse. Calibrating in 3 seconds...")
    await asyncio.sleep(3)

    calibrate(
        motion.gx,
        motion.gy
    )

    print("Mouse control started")

    last_packets = 0

    while True:

        if motion.packets != last_packets:

            last_packets = motion.packets

            gx = motion.gx
            gy = motion.gy

            dx, dy = process(gx, gy)

            print(
                f"gyro x={gx} y={gy} "
                f"-> mouse dx={dx:.2f} dy={dy:.2f}"
            )

            mouse.move(dx, dy)

        await asyncio.sleep(0.005)


asyncio.run(main())