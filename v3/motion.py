"""
Shared motion state.
Every module imports this.
"""

from dataclasses import dataclass
import time


@dataclass
class MotionState:
    gx: float = 0.0
    gy: float = 0.0
    gz: float = 0.0

    button: bool = False

    packets: int = 0
    last_packet: float = time.perf_counter()


motion = MotionState()