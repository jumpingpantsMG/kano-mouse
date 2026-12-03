"""
Kano Mouse V3 Motion Filters
"""

from settings import (
    DEADZONE,
    X_GAIN,
    Y_GAIN,
    CURVE,
    MAX_SPEED,
    SPIKE_LIMIT,
    SMOOTHING
)

from utils import deadzone, curve, clamp


last_x = 0
last_y = 0
center_x = 0
center_y = 0
calibrated = False


def calibrate(gx, gy):
    global center_x, center_y, calibrated

    center_x = gx
    center_y = gy
    calibrated = True

    print("Calibrated:", center_x, center_y)


def process(gx, gy):
    global last_x, last_y

    if not calibrated:
        return 0, 0

    gx -= center_x
    gy -= center_y
    # Ignore impossible spikes
    if abs(gx) > SPIKE_LIMIT:
        gx = 0

    if abs(gy) > SPIKE_LIMIT:
        gy = 0

    # Deadzone
    gx = deadzone(gx, DEADZONE)
    gy = deadzone(gy, DEADZONE)

    # Non-linear response curve
    gx = curve(gx, CURVE)
    gy = curve(gy, CURVE)

    # Gain
    dx = -gx * X_GAIN
    dy = -gy * Y_GAIN
    
    # Limit speed
    dx = clamp(dx, -MAX_SPEED, MAX_SPEED)
    dy = clamp(dy, -MAX_SPEED, MAX_SPEED)

    # Smoothing
    dx = last_x + (dx - last_x) * SMOOTHING
    dy = last_y + (dy - last_y) * SMOOTHING

    last_x = dx
    last_y = dy

    return dx, dy