from pymycobot import MyCobot280

class RobotConnection:
    def __init__(self):
        self.port = "/dev/ttyAMA0"
        self.baud = 1000000
        self.mc = MyCobot280(self.port, self.baud)
        self.mc.focus_all_servos()
        
    def __getattr__(self, item):
        return getattr(self.mc, item)
        
    