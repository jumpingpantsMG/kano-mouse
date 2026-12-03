import asyncio
from oldStuff.wand import KanoWand


class Tester:

    async def start(self):

        self.wand = KanoWand()

        await self.wand.connect()

        print("Move wand around")
        print("Watching quaternion values")

        await self.wand.subscribe_orientation(
            self.orientation
        )

        while True:
            await asyncio.sleep(1)


    def orientation(self, data):

        y = int.from_bytes(data[0:2], "little", signed=True)
        x = -int.from_bytes(data[2:4], "little", signed=True)
        w = -int.from_bytes(data[4:6], "little", signed=True)
        z = int.from_bytes(data[6:8], "little", signed=True)

        print(
            f"X:{x:6}  Y:{y:6}  Z:{z:6}  W:{w:6}"
        )


asyncio.run(Tester().start())