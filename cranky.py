#!/usr/bin/env python3
"""cranky: metres a bicycle travels per turn of the pedals."""
import sys
from math import pi


def calc(chainring, cog, wheel_mm):
    """cranky takes chainring, cog, wheel_mm."""
    return round(chainring/cog*wheel_mm*pi/1000, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: cranky.py chainring cog wheel_mm")
    cranky_in = [float(x) for x in sys.argv[1:]]
    print(calc(*cranky_in), "metres per turn")
