import asyncio
import pyautogui

from oldStuff.wand import KanoWand


class KanoMouse:

    def __init__(self):

        self.mouse = pyautogui

        self.screen_w, self.screen_h = self.mouse.size()

        self.last_x = 0
        self.last_y = 0

        self.smoothing = 0.5

        self.enabled = True


    async def start(self):

        self.wand = KanoWand()

        await self.wand.connect()

        print()
        print("===== Kano Quaternion Mouse =====")
        print("Move the wand to control the cursor")
        print("Press Ctrl+C to stop")
        print()

        await self.wand.subscribe_orientation(
            self.orientation
        )

        await self.wand.subscribe_button(
            self.button
        )

        while True:
            await asyncio.sleep(1)



    def parse_quaternion(self, data):

        # Same decoding as Kano's library

        y = int.from_bytes(
            data[0:2],
            "little",
            signed=True
        )

        x = -int.from_bytes(
            data[2:4],
            "little",
            signed=True
        )

        w = -int.from_bytes(
            data[4:6],
            "little",
            signed=True
        )

        z = int.from_bytes(
            data[6:8],
            "little",
            signed=True
        )

        return x, y, z, w



    def orientation(self, data):

        x, y, z, w = self.parse_quaternion(data)


        # normalize quaternion values

        x = max(-1000, min(1000, x))
        y = max(-1000, min(1000, y))


        target_x = self.screen_w * (
            (x + 1000) / 2000
        )

        target_y = self.screen_h * (
            1 - ((y + 1000) / 2000)
        ) 

        # keep inside screen

        target_x = max(
            0,
            min(self.screen_w, target_x)
        )

        target_y = max(
            0,
            min(self.screen_h, target_y)
        )


        # Smooth movement

        self.last_x += (
            target_x - self.last_x
        ) * self.smoothing


        self.last_y += (
            target_y - self.last_y
        ) * self.smoothing


        self.mouse.moveTo(
            int(self.last_x),
            int(self.last_y)
        )



    async def button(self, pressed):

        if pressed:

            print("CLICK")

            self.mouse.click()



async def main():

    mouse = KanoMouse()

    await mouse.start()



asyncio.run(main())