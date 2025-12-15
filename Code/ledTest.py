'''
REQUIRES:
    * ledPixelsPico.py
    * neopixel.mpy
'''

import board
from ledPixelsPico import *

ledPix = ledPixels(35, board.GP0)

#ledPix.light(4, (0, 100, 0))
ledPix.brightness = 0.1
ledPix.rainbow(speed=0.005)
print("Hello World")