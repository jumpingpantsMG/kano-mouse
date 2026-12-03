import math


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


def deadzone(value, zone):
    if abs(value) < zone:
        return 0.0
    return value


def curve(value, exponent):
    if value == 0:
        return 0

    return math.copysign(abs(value) ** exponent, value)