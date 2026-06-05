

class Movement:

    def __init__(self, robot):
        self.robot = robot


    def angles_move(self, angles, speed, sync):
        if sync == "down":
            print("Sync move")
            self.robot.connection.sync_send_angles(angles, speed)

        else:
            print("NOT sync move")
            self.robot.connection.send_angles(angles, speed)
        
    def angle_move(self, join, angle, speed):
        self.robot.connection.send_angle(join, angle, speed)

    def mov_jog_angle(self, join, value):
        self.robot.connection.jog_increment_angle(join, value, 30)

        