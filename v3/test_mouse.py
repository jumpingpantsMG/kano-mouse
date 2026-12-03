from mouse import MouseController
import time


mouse = MouseController()

print("Moving mouse in 3 seconds...")
time.sleep(3)

mouse.move(200, 0)

print("Done")