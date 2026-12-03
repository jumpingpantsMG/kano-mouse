import json


class Mapping:

    def __init__(self, filename="calibration.json"):

        with open(filename, "r") as f:
            data = json.load(f)

        self.center = data["CENTER"]
        self.tl = data["TOP LEFT"]
        self.tr = data["TOP RIGHT"]
        self.bl = data["BOTTOM LEFT"]
        self.br = data["BOTTOM RIGHT"]

        # Average left/right rolls
        self.left_roll = (
            self.tl["roll"] +
            self.bl["roll"]
        ) / 2

        self.right_roll = (
            self.tr["roll"] +
            self.br["roll"]
        ) / 2

        # Average top/bottom pitches
        self.top_pitch = (
            self.tl["pitch"] +
            self.tr["pitch"]
        ) / 2

        self.bottom_pitch = (
            self.bl["pitch"] +
            self.br["pitch"]
        ) / 2


    def map(self, pitch, roll):

        x = (
            (roll - self.left_roll)
            /
            (self.right_roll - self.left_roll)
        )

        y = (
            (pitch - self.top_pitch)
            /
            (self.bottom_pitch - self.top_pitch)
        )

        x = max(0.0, min(1.0, x))
        y = max(0.0, min(1.0, y))

        return x, y