# Wooden LED Fiber Optic Lamp, by Peter Seddon
# https://github.com/pseddonxvi/Wooden-Fiber-Optic-Lamp?tab=readme-ov-file
# S/N
# Mfg. date:
# FW date: 12/11/26

import board
import neopixel
from ledPixelsPico import *
import touchio

#LED setup
nPix = 35
pix = ledPixels(nPix, board.GP27)
activeLeds = [0, 2, 3, 5, 7, 9, 11, 12, 14, 16, 18, 20, 21, 23, 25, 27, 29, 30, 32, 34] #Only lighting the LEDs that shine into the fiber optics, this helps reduce energy consumption.

#Adjust brightness below using a scale of 0-1
pix.brightness = 1

#Touch sensor setup
touch = touchio.TouchIn(board.GP26)
print("Start touch", touch.value)

#Color cycling
switch = True
mode="rainbow"
print(mode)

while True:
    
    if mode=="rainbow":
        
        for j in range(255):
            for i in activeLeds:
                pixel_index = (i * 256 // pix.nPix) + j
                pix.pixels[i] = pix.wheel(pixel_index & 255, 0.5)
            if touch.value:
                mode="purple"
                print(mode)
                time.sleep(0.5)
                break
            pix.pixels.show()
            time.sleep(0.01)
            
    if mode=="purple":
        for i in activeLeds:
            pix.pixels[i] = (255, 0, 255)
        pix.pixels.show()
        if touch.value:
            mode="seafoam"
            print(mode)
            time.sleep(0.5)

    if mode=="seafoam":
        for i in activeLeds:
            pix.pixels[i] = (0, 255, 110)
        pix.pixels.show()
        if touch.value:
            mode="vanilla"
            print(mode)
            time.sleep(0.5)
 
    if mode=="vanilla":
        for i in activeLeds:
            pix.pixels[i] = (255, 255, 50)
        pix.pixels.show()    
        if touch.value:
            mode="red"
            print(mode)
            time.sleep(0.5)

    if mode=="red":
        for i in activeLeds:
            pix.pixels[i] = (255, 0, 0)
        pix.pixels.show()
        if touch.value:
            mode="green"
            print(mode)
            time.sleep(0.5)

    if mode=="green":
        for i in activeLeds:
            pix.pixels[i] = (10, 255, 0)
        pix.pixels.show()
        if touch.value:
            mode="blue"
            print(mode)
            time.sleep(0.5)

    if mode=="blue":
        for i in activeLeds:
            pix.pixels[i] = (0, 10, 255)
        pix.pixels.show()
        if touch.value:
            mode="pink"
            print(mode)
            time.sleep(0.5)

    if mode=="pink":
        for i in activeLeds:
            pix.pixels[i] = (255, 10, 100)
        pix.pixels.show()
        if touch.value:
            mode="cyan"
            print(mode)
            time.sleep(0.5)

    if mode=="cyan":
        for i in activeLeds:
            pix.pixels[i] = (0, 150, 150)
        pix.pixels.show()
        if touch.value:
            mode="orange"
            print(mode)
            time.sleep(0.5)
            
    if mode=="orange":
        for i in activeLeds:
            pix.pixels[i] = (255, 70, 0)
        pix.pixels.show()
        if touch.value:
            mode="purple2"
            print(mode)
            time.sleep(0.5)

    if mode=="purple2":
        for i in activeLeds:
            pix.pixels[i] = (228, 26, 255)
        pix.pixels.show()
        if touch.value:
            mode="yellow"
            print(mode)
            time.sleep(0.5)
            
    if mode=="yellow":
        for i in activeLeds:
            pix.pixels[i] = (255, 165, 0)
        pix.pixels.show()
        if touch.value:
            mode="crimsion"
            print(mode)
            time.sleep(0.5)
            
    if mode=="crimsion":
        for i in activeLeds:
            pix.pixels[i] = (255, 26, 26)
        pix.pixels.show()
        if touch.value:
            mode="uranium"
            print(mode)
            time.sleep(0.5)
 
    if mode=="uranium":
        for i in activeLeds:
            pix.pixels[i] = (60, 133, 0)
        pix.pixels.show()
        if touch.value:
            mode="perrywinkle"
            print(mode)
            time.sleep(0.5)
            
    if mode=="perrywinkle":
        for i in activeLeds:
            pix.pixels[i] = (117, 66, 255)
        pix.pixels.show()
        if touch.value:
            mode="off"
            print(mode)
            time.sleep(0.5)

    if mode=="off":
        pix.setColor((0, 0, 0))
        if touch.value:
            print(mode)
            mode="rainbow"
            time.sleep(0.5)