import kivy
from kivy.uix.boxlayout import BoxLayout
from kivy.app import App
from robot import Robot


class MainScreen(BoxLayout):


    def __init__(self, **kwargs):
        super(MainScreen, self).__init__(**kwargs)

        self.robot = Robot()
        self.button_id = ["",
                    self.ids.servo_j1.state,
                    self.ids.servo_j2.state,
                    self.ids.servo_j3.state,
                    self.ids.servo_j4.state,
                    self.ids.servo_j5.state,
                    self.ids.servo_j6.state
        ]

    def servo_on(self):
        self.robot.servo.all_servo_on()
        self.ids.servo_j1.state = "down"
        self.ids.servo_j2.state = "down"
        self.ids.servo_j3.state = "down"
        self.ids.servo_j4.state = "down"
        self.ids.servo_j5.state = "down"
        self.ids.servo_j6.state = "down"


    def servo_off(self):
        self.robot.servo.all_servo_off()
        self.ids.servo_j1.state = "normal"
        self.ids.servo_j2.state = "normal"
        self.ids.servo_j3.state = "normal"
        self.ids.servo_j4.state = "normal"
        self.ids.servo_j5.state = "normal"
        self.ids.servo_j6.state = "normal"
    
    def save_position(self, type):
        if type == "add":
            self.robot.step.add_step()
        if type == "insert":
            self.robot.step.insert_step()

    def replay(self):
        self.ids.servo_j1.state = "down"
        self.ids.servo_j2.state = "down"
        self.ids.servo_j3.state = "down"
        self.ids.servo_j4.state = "down"
        self.ids.servo_j5.state = "down"
        self.ids.servo_j6.state = "down"
        self.robot.step.replay_prog()
        

    def toggle(self, join):
        
        self.robot.servo.toggle_servo(join)
        if self.robot.servo.join_status[join]:
            self.button_id[join] = "down"
        else:
            self.button_id[join] = "normal"

    def move_angle(self, join):
        try:
            angles = [
                float(self.ids.angle_j1.text),
                float(self.ids.angle_j2.text),
                float(self.ids.angle_j3.text),
                float(self.ids.angle_j4.text),
                float(self.ids.angle_j5.text),
                float(self.ids.angle_j6.text)
            ]
            speed = int(self.ids.angle_speed.text)
            self.robot.movement.angle_move(join, angles[join-1], speed)
        except ValueError:
            pass


    def get_angles(self):
        print(self.robot.connection.get_angles())
        angles = self.robot.connection.get_angles()
        self.ids.lbl_angle_j1.text = str(angles[0])
        self.ids.lbl_angle_j2.text = str(angles[1])
        self.ids.lbl_angle_j3.text = str(angles[2])
        self.ids.lbl_angle_j4.text = str(angles[3])
        self.ids.lbl_angle_j5.text = str(angles[4])
        self.ids.lbl_angle_j6.text = str(angles[5])

    def move_angles(self):
        try:
            angles = [
                float(self.ids.angle_j1.text),
                float(self.ids.angle_j2.text),
                float(self.ids.angle_j3.text),
                float(self.ids.angle_j4.text),
                float(self.ids.angle_j5.text),
                float(self.ids.angle_j6.text)
            ]

            speed = int(self.ids.angle_speed.text)
            sync = self.ids.angle_sync.state
            self.robot.movement.angles_move(angles, speed, sync)
        except ValueError:
            pass

    def copy_angles(self):
        angles = self.robot.connection.get_angles()
        self.ids.angle_j1.text = str(angles[0])
        self.ids.angle_j2.text = str(angles[1])
        self.ids.angle_j3.text = str(angles[2])
        self.ids.angle_j4.text = str(angles[3])
        self.ids.angle_j5.text = str(angles[4])
        self.ids.angle_j6.text = str(angles[5])

    def jog_join_angle(self, join, value):
        self.robot.movement.mov_jog_angle(join, value)
        print(f"Jog join {join}, of {value} degree")

    def move_one_step(self, direction):
        self.ids.servo_j1.state = "down"
        self.ids.servo_j2.state = "down"
        self.ids.servo_j3.state = "down"
        self.ids.servo_j4.state = "down"
        self.ids.servo_j5.state = "down"
        self.ids.servo_j6.state = "down"
        self.robot.step.step_by_step(direction)

    def go_to_pos(self, position):
        self.ids.servo_j1.state = "down"
        self.ids.servo_j2.state = "down"
        self.ids.servo_j3.state = "down"
        self.ids.servo_j4.state = "down"
        self.ids.servo_j5.state = "down"
        self.ids.servo_j6.state = "down"
        self.robot.step.play_step(position)




class MainApp(App):
    def build(self):
        return MainScreen()

if __name__ == "__main__":
    MainApp().run()
