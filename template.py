from utime import ticks_ms
from pico_config import PinConfig
from utils import REPLHandler


class OrderState:
    IDLE =  1
    STATE = 5
    CLEAN_UP = 10

    @classmethod
    def get_name(cls, value):
        for name, val in cls.__dict__.items():
            if val == value:
                return name
        return None


class Template(PinConfig):
    TEMPLATE_TIME = 1000

    def __init__(self) -> None:

        # State machine
        self.state = OrderState.IDLE
        self.state_saver = None
        self.state_setup = True
        self.ticks_saver = ticks_ms()

        # REPL handler
        self.repl_handler = REPLHandler()
        self.repl_handler.add_command("test", self.test)

    def test(self):
        print("Test has triggered!")
        parameter = self.repl_handler.get_param()
        if parameter:
            print("Parameter:", parameter)

    def update(self):
        current_ticks = ticks_ms()

        # Check States
        if self.state != self.state_saver:
            self.state_saver = self.state
            self.state_setup = True
            print('State:', OrderState.get_name(self.state))
        else:
            self.state_setup = False

        # ---- IDLE ----
        if self.state == OrderState.IDLE:
            # State setup
            if self.state_setup:
                pass
            # Start button was pressed -> STATE
            if self.but_start.get_state():
                self.state = OrderState.STATE

        # ---- STATE ----
        elif self.state == OrderState.STATE:
            # State setup
            if self.state_setup:
                self.ticks_saver = current_ticks
            # Template time over -> CLEAN_UP
            if current_ticks - self.ticks_saver >= self.TEMPLATE_TIME:
                self.state = OrderState.CLEAN_UP
        
        # ---- CLEAN_UP ----
        elif self.state == OrderState.CLEAN_UP:
            # State setup
            if self.state_setup:
                pass
            # Reset button was pressed -> IDLE
            if self.but_reset.get_state():
                self.state = OrderState.IDLE