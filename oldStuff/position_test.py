import asyncio
from kanowandasync import Wand

ADDRESS = "FF3B0FCC-C96D-A99C-3A46-619D6C3237E7"

class TestWand(Wand):
    async def on_position(self, x, y, pitch, roll):
        print(
            f"X={x:5d}  Y={y:5d}  Pitch={pitch:5d}  Roll={roll:5d}",
            end="\r",
            flush=True,
        )

async def main():
    loop = asyncio.get_running_loop()

    wand = TestWand(
        ADDRESS,
        "Kano-Wand-0f-9d-8d",
        loop,
        debug=False,
    )

    await wand.connect()
    await wand.subscribe_position()

    print("Move the wand...")

    while True:
        await asyncio.sleep(1)

asyncio.run(main())
