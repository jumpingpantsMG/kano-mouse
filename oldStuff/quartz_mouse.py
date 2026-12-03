from Quartz.CoreGraphics import (
    CGEventCreateMouseEvent,
    CGEventPost,
    kCGEventMouseMoved,
    kCGEventLeftMouseDown,
    kCGEventLeftMouseUp,
    kCGHIDEventTap,
    kCGMouseButtonLeft,
    CGEventGetLocation,
    CGEventCreate,
)


class QuartzMouse:

    def __init__(self):
        pass

    def position(self):
        event = CGEventCreate(None)
        loc = CGEventGetLocation(event)
        return loc.x, loc.y

    def move(self, x, y):
        event = CGEventCreateMouseEvent(
            None,
            kCGEventMouseMoved,
            (x, y),
            kCGMouseButtonLeft,
        )

        CGEventPost(kCGHIDEventTap, event)

    def down(self):
        x, y = self.position()

        event = CGEventCreateMouseEvent(
            None,
            kCGEventLeftMouseDown,
            (x, y),
            kCGMouseButtonLeft,
        )

        CGEventPost(kCGHIDEventTap, event)

    def up(self):
        x, y = self.position()

        event = CGEventCreateMouseEvent(
            None,
            kCGEventLeftMouseUp,
            (x, y),
            kCGMouseButtonLeft,
        )

        CGEventPost(kCGHIDEventTap, event)