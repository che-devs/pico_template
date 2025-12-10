import sys
import select


class REPLHandler:
    def __init__(self):
        self._commands = {}
        self._default_handler = lambda: print("Oops! Unrecognized command.")
    
    def check(self, user_input:str):
        parts = user_input.split()
        cmd = parts[0]
        self._params = parts[1:]
        
        # Execute the command if it exists, or fallback to the default handler
        self._commands.get(cmd, self._default_handler)()
    
    def add_command(self, command, callback):
        self._commands[command] = callback
        print(f"Command '{command}' added.")
    
    def set_default_handler(self, callback):
        self._default_handler = callback
    
    def get_param(self, index=0):
        return self._params[index] if 0 <= index < len(self._params) else None

    def param_count(self):
        return len(self._params)

    def update(self):
        if select.select([sys.stdin], [], [], 0)[0]:
            line = sys.stdin.readline()  # Read and decode available line
            self.check(line.strip())  # check the line (without newline at the end)
