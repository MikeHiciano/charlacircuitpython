
import time
import board
import digitalio
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS


led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT
keypress_pins = [board.GP2, board.GP8]
for pin in keypress_pins:
    pin.direction = digitalio.Direction.INPUT
    pin.pull = digitalio.Pull.UP

while True:
    for pin in keypress_pins:
        if not pin.value:
            led.value = True
            keyboard = Keyboard()
            keyboard_layout = KeyboardLayoutUS(keyboard)
            keyboard.press(Keycode.A)
            time.sleep(0.1)
            keyboard.release_all()
            time.sleep(0.5)
        else:
            led.value = False
