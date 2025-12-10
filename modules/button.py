class Button:
    def __init__(self, name, pin, led=None):
        self.name = name
        self.pin = pin
        self.led = led
        self.state = False
        self.state_change = False

    def update(self):
        if self.state == False and self.pin.value() == False:
            self.state = True
            self.set_led_on()
        elif self.state == True and self.pin.value() == True:
            self.state = False
            self.set_led_off()

        if self.state_change != self.state:
            self.state_change = self.state
            if self.state:
                print(f"{self.name} was pressed")
            else:
                print(f"{self.name} was released")

    def get_state(self):
        return self.state

    def set_led_on(self):
        if self.led != None:
            self.led.on()

    def set_led_off(self):
        if self.led != None:
            self.led.off()
