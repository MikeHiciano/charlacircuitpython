import time
import board
import neopixel

# Initialize 1 NeoPixel on the board's built-in NeoPixel pin
# Change board.NEOPIXEL to your data pin (e.g., board.D1 or board.GP22) if using an external strip
# Change 1 to the total number of LEDs in your strip
pixels = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.2)

while True:
    pixels.fill((255, 0, 0))  # Turn red (R, G, B)
    time.sleep(0.5)
    pixels.fill((0, 0, 0))    # Turn off
    time.sleep(0.5)
