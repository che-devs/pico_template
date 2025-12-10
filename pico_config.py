from machine import Pin, SPI, PWM, UART, ADC
from modules import Button


print("Pico Template")
print("pico is booting..")


class PinConfig:
    # Assign GPIO Pins
    but_start_pin = Pin(2, Pin.IN, Pin.PULL_UP)
    but_reset_pin = Pin(3, Pin.IN, Pin.PULL_UP)

    led_but_start_pin = Pin(4, Pin.OUT)
    led_but_reset_pin = Pin(5, Pin.OUT)

    blink_pin = Pin(25, Pin.OUT)

    # Load modules
    but_start = Button("Start Button", but_start_pin, led_but_start_pin)
    but_reset = Button("Reset Button", but_reset_pin, led_but_reset_pin)
