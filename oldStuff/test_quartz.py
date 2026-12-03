from oldStuff.quartz_mouse import QuartzMouse
import time

mouse = QuartzMouse()

print(mouse.position())

time.sleep(2)

mouse.move(500, 500)