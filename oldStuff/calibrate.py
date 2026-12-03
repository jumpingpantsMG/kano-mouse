import asyncio
from oldStuff.wand import KanoWand
import struct
import math
import pyautogui


QUATERNION_CHAR = "64a70002-f691-4b93-a6f4-0968f5b648f8"
BUTTON_CHAR = "64a7000a-f691-4b93-a6f4-0968f5b648f8"


current_orientation = None
button_pressed = asyncio.Event()


def decode_orientation(data):
    global current_orientation

    y, x, w, z = struct.unpack("<hhhh", data)

    x = -x
    w = -w

    length = math.sqrt(x*x + y*y + z*z + w*w)

    x /= length
    y /= length
    z /= length
    w /= length

    yaw = math.degrees(math.atan2(
        2*(w*z + x*y),
        1 - 2*(y*y + z*z)
    ))

    pitch = math.degrees(math.asin(
        max(-1, min(1, 2*(w*y - z*x)))
    ))

    current_orientation = {
        "yaw": yaw,
        "pitch": pitch
    }


def orientation_callback(data):
    decode_orientation(data)


def button_callback(data):
    if data[0] == 1:
        button_pressed.set()


async def wait_for_button():
    button_pressed.clear()
    await button_pressed.wait()


async def calibrate_point(name):

    print()
    print("========================")
    print(f"Move mouse to {name}")
    print("Hold wand where you want the cursor there")
    print("Press Kano button")
    print("========================")

    await wait_for_button()

    print("Saved!")

    return current_orientation.copy()


async def main():

    wand = KanoWand()

    await wand.connect()

    await wand.subscribe_orientation(
        orientation_callback
    )

    await wand.subscribe_button(
        button_callback
    )

    print("Kano calibration starting")

    corners = {}

    corners["top_left"] = await calibrate_point(
        "TOP LEFT"
    )

    corners["top_right"] = await calibrate_point(
        "TOP RIGHT"
    )

    corners["bottom_left"] = await calibrate_point(
        "BOTTOM LEFT"
    )

    corners["bottom_right"] = await calibrate_point(
        "BOTTOM RIGHT"
    )


    print()
    print("Calibration complete!")
    print(corners)


asyncio.run(main())
