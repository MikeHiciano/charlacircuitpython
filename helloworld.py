import time
import board
import digitalio

led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

print("Hola mundo desde la Pico W")

while True:
    led.value = True
    time.sleep(0.5)
    led.value = False
    time.sleep(0.5)