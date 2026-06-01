import json

class Step:
    def __init__(self, robot):
        self.robot = robot
        
#         self.mc = connection
        self.motion_program = []
        self.motion_speed = 30
        self.step = 1
        
    def add_step_pos(self):
        self.motion_program.append({"step":self.step, "angle":self.robot.connection.get_angles(), "speed":self.motion_speed})
        self.step = self.step + 1
        
    def save_program(self):
        file = input("\n\n Enter file name: ")
        with open(file + ".json", "w") as f:
            data = {"steps": self.motion_program}
            json.dump(data, f, indent=4)
            
    def load_program(self):
        file = input("\n\nEnter file name to load: ")
        with open(file, 'r') as f:
            data = json.load(f)
        self.motion_program = data["steps"]
        
    def clear_program(self):
        self.step = 1
        self.motion_program = []
        
    def get_program(self):
        return self.motion_program
    
    def set_motion_speed(speed):
        self.motion_speed = speed
        
    def replay_prog(self):
        self.robot.servo.all_servo_on()
        for s in self.motion_program:
    #           print(step)
            self.robot.connection.sync_send_angles(s["angle"], s["speed"])