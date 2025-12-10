from pico_config import PinConfig

class Blink(PinConfig):
    def update(self):
        self.blink_pin.toggle()