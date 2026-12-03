"""
Native macOS mouse controller using Quartz.
"""

import Quartz
import time


class MouseController:
    def __init__(self):
        self.last_move = time.perf_counter()


    def position(self):
        """
        Get current cursor position.
        """

        event = Quartz.CGEventCreate(None)
        loc = Quartz.CGEventGetLocation(event)

        return loc.x, loc.y


    def move(self, dx, dy):
        """
        Move cursor by delta.
        """

        x, y = self.position()

        new_x = x + dx
        new_y = y + dy

        Quartz.CGWarpMouseCursorPosition(
            (new_x, new_y)
        )


    def left_down(self):
        """
        Press left mouse button.
        """

        x, y = self.position()

        event = Quartz.CGEventCreateMouseEvent(
            None,
            Quartz.kCGEventLeftMouseDown,
            (x, y),
            Quartz.kCGMouseButtonLeft
        )

        Quartz.CGEventPost(
            Quartz.kCGHIDEventTap,
            event
        )


    def left_up(self):
        """
        Release left mouse button.
        """

        x, y = self.position()

        event = Quartz.CGEventCreateMouseEvent(
            None,
            Quartz.kCGEventLeftMouseUp,
            (x, y),
            Quartz.kCGMouseButtonLeft
        )

        Quartz.CGEventPost(
            Quartz.kCGHIDEventTap,
            event
        )


    def click(self):
        self.left_down()
        time.sleep(0.01)
        self.left_up()