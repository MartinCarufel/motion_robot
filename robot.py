from robot_connection import RobotConnection
from servo import Servo
from step import Step
from movement import Movement

class Robot:
    def __init__(self):
        self.connection = RobotConnection()
        self.servo = Servo(self)
        self.step = Step(self)
        self.movement = Movement(self)

    


