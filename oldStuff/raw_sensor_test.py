import asyncio
import struct

from oldStuff.wand import KanoWand


RAW_CHARS = [
    "64a7000a-f691-4b93-a6f4-0968f5b648f8",
    "64a7000c-f691-4b93-a6f4-0968f5b648f8",
    "64a70014-f691-4b93-a6f4-0968f5b648f8",
]


class SensorTest:

    async def start(self):

        self.wand = KanoWand()

        await self.wand.connect()

        print("\nRAW SENSOR TEST")
        print("Hold still first...")
        print("Ctrl+C to stop\n")


        for char in RAW_CHARS:

            await self.wand.client.start_notify(
                char,
                lambda _, data, c=char:
                    self.packet(c, data)
            )


        while True:
            await asyncio.sleep(1)



    def packet(self, char, data):

        values = []

        # Convert every 2 bytes into signed integer
        for i in range(0, len(data)-1, 2):

            value = struct.unpack(
                "<h",
                data[i:i+2]
            )[0]

            values.append(value)


        print(
            char[-8:],
            values
        )



asyncio.run(
    SensorTest().start()
)