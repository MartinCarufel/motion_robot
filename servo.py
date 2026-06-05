class Servo:
    
    def __init__(self, robot):
        self.robot = robot
#         self.mc = connection
        self.join_status = [1, 1, 1, 1, 1, 1, 1]
    
    def all_servo_on(self):
        print("Call all_servo_on")
        self.robot.connection.focus_all_servos()
        for i in range(1,7,1):
            self.join_status[i] = 1
            
    def all_servo_off(self):
        print("Call all_servo_off")
        for x in range(1,7,1):
            self.robot.connection.release_servo(x)
            self.join_status = [0, 0, 0, 0, 0, 0, 0]
            
    def toggle_servo(self, join):
        if self.join_status[join] == 1:
            print(f"join {join} is off")
            self.robot.connection.release_servo(join)
            self.join_status[join] = 0
            
        else:
            print(f"join {join} is on")
            self.robot.connection.focus_servo(join)
            self.join_status[join] = 1
            