import asyncio
import json
import math
import struct

from oldStuff.wand import KanoWand


POINTS = [
    "CENTER",
    "TOP LEFT",
    "TOP RIGHT",
    "BOTTOM LEFT",
    "BOTTOM RIGHT"
]


class Calibration:

    def __init__(self):
        self.wand = KanoWand()

        self.yaw = 0.0
        self.pitch = 0.0

        self.button = False
        self.last_button = False

        self.samples = []

        self.results = {}


    def orientation(self, data):

        y, x, w, z = struct.unpack("<hhhh", data)

        # Kano coordinate correction
        x = -x
        w = -w

        length = math.sqrt(
            x*x + y*y + z*z + w*w
        )

        x /= length
        y /= length
        z /= length
        w /= length


        # Quaternion -> Euler

        self.yaw = math.degrees(math.atan2(
            2*(w*z + x*y),
            1 - 2*(y*y + z*z)
        ))


        self.pitch = math.degrees(math.asin(
            max(-1, min(1,
            2*(w*y - z*x)))
        ))


    async def button_callback(self, pressed):
        self.button = pressed


    async def capture_average(self):

        self.samples.clear()

        end = asyncio.get_running_loop().time() + 0.5

        while asyncio.get_running_loop().time() < end:

            self.samples.append(
                (
                    self.yaw,
                    self.pitch
                )
            )

            await asyncio.sleep(0.01)


        avg_yaw = sum(
            y for y, p in self.samples
        ) / len(self.samples)


        avg_pitch = sum(
            p for y, p in self.samples
        ) / len(self.samples)


        return avg_yaw, avg_pitch



    async def run(self):

        await self.wand.connect()

        await self.wand.subscribe_orientation(
            self.orientation
        )

        await self.wand.subscribe_button(
            self.button_callback
        )


        print("\n===== Kano Wand Calibration =====\n")


        for point in POINTS:

            print(f"Point at {point}")
            print("Hold still...")
            print("Press button...")


            while True:

                if self.button and not self.last_button:

                    print("Capturing...")

                    yaw, pitch = await self.capture_average()


                    self.results[point] = {
                        "yaw": yaw,
                        "pitch": pitch
                    }


                    print(
                        f"Saved "
                        f"Yaw={yaw:.2f}° "
                        f"Pitch={pitch:.2f}°"
                    )

                    break


                self.last_button = self.button

                await asyncio.sleep(0.01)


            # wait for release
            while self.button:
                self.last_button = self.button
                await asyncio.sleep(0.01)


            self.last_button = False

            print()


        with open("calibration.json", "w") as f:
            json.dump(
                self.results,
                f,
                indent=4
            )


        print("\nCalibration complete!")
        print("Saved calibration.json")


        await self.wand.disconnect()



asyncio.run(Calibration().run())