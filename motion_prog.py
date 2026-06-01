from pymycobot import MyCobot280
from pymycobot.genre import Angle, Coord
from time import sleep
import getch
import os
import json
from robot import Robot


class Coord:
    x = 1
    y = 2
    z = 3
    rx = 4
    ry = 5
    rz = 6
    
    def jog_coor(value):
        
        if value in ['x', 'X']:
            cart = 1
        elif value in ['y', 'Y']:
            cart =2
        else:
            cart =3
        
        if value.islower():
            direction = 0
        else:
            direction = 1
            
        return {'cart':cart, 'direction':direction}


def main():
#     port = "/dev/ttyAMA0"
#     baud = 1000000
#     mc = MyCobot280(port, baud)
#     join_status = [0, 0, 0, 0, 0, 0, 0]
    
    
#     print(join_status)
    robot = Robot()
    
    
    
    
    while True:
    #     os.system('clear')
        print("1 to 6 - Servo 1 release or On")
        print("9 - All Servo On")
        print("0 - All Servo Off")
        print("x - Jog in x -")
        print("X - Jog in x +")
        print("y - Jog in y -")
        print("Y - Jog in y +")
        print("z - Jog in z -")
        print("Z - Jog in z +")
        print("s - Set motion speed")
        print("<space> - record position")
        print("r - To replay the program")
        print("c - clear program")
        print("w - Save to file")
        print("l - Load file")
        print("q - for QUIT")
        print("Make your choice: ", end="")
    #     choice = input()

        choice = getch.getch()
    #     choice = getch.getch().decode('utf-8')
              
        if choice in ['1', '2', '3', '4', '5', '6']:
            robot.servo.toggle_servo(int(choice))
#             svo.toggle_servo(choice)
#             toggle_servo(int(choice))
              
        if choice == '9':
            print("all servo ON")
            robot.servo.all_servo_on()
#             svo.all_servo_on()
#             all_servo_on()
            
        if choice == '0':
            print("all servo OFF")
            robot.servo.all_servo_off()
#             svo.all_servo_off()
#             all_servo_off()
            
        if choice == ' ':
            robot.step.add_step_pos()
#             stp.add_step_pos()
#             motion_program.append({"step":step, "angle":mc.get_angles(), "speed":motion_speed})
#             step = step + 1
    #         motion_program.append(mc.get_angles())
            
        if choice in ['s', 'S']:
            robot.step.set_motion_speed(input("\n\nEnter motion speed: "))
#             stp.motion_program(input("\n\nEnter motion speed: "))
        
        if choice in ['c', 'C']:
            robot.step.clear_program()
#             stp.clear_program()
#             step = 1
#             motion_program = []
        
            
        if choice in ['r', 'R']:
            robot.step.replay_prog()
#             stp.replay_prog()
            
    #         print(motion_program)
    #         getch.getch()
#             all_servo_on()
#             for step in motion_program:
    #             print(step)
#                 mc.sync_send_angles(step["angle"], step["speed"])
                
        if choice in ['w', 'W']:
#             robot.step.save
            robot.step.save_program()
    #         print("\n\n Enter file name: ")
#             file = input("\n\n Enter file name: ")
#             with open(file + ".json", "w") as f:
#                 data = {"steps": motion_program}
#                 json.dump(data, f, indent=4)
                
        if choice in ['l', 'L']:
            robot.step.load_program()
#             stp.load_program()
#             file = input("\n\nEnter file name to load: ")
#             with open(file, 'r') as f:
#                 data = json.load(f)
#             motion_program = data["steps"]
                
        if choice in ['x', 'X', 'y', 'Y', 'z', 'Z']:
    #         print("jog")
    #         print(Coord.jog_coor(choice)['cart'], Coord.jog_coor(choice)['direction'])
    #         getch.getch()
            p = mc.get_coords()
            print(p)
            if choice == 'x':
                print("x neg")
                new_position = [p[0]-5, p[1], p[2], p[3], p[4], p[5]]
            if choice == 'X':
                print("x pos")
                new_position = [p[0]+5, p[1], p[2], p[3], p[4], p[5]]
            if choice == 'y':
                print("y neg")
                new_position = [p[0], p[1]-5, p[2], p[3], p[4], p[5]]
            if choice == 'Y':
                print("y pos")
                new_position = [p[0], p[1]+5, p[2], p[3], p[4], p[5]]
            if choice == 'z':
                print("Z neg")
                new_position = [p[0], p[1], p[2]-5, p[3], p[4], p[5]]
            if choice == 'Z':
                print("Z pos")
                new_position = [p[0], p[1], p[2]+5, p[3], p[4], p[5]]
            mc.send_coords(new_position, 20, 0)
            sleep(2)
            p = mc.get_coords()
            print(p)
                
            
            
    #         mc.jog_coord(Coord.jog_coor(choice)['cart'], Coord.jog_coor(choice)['direction'], 30)
    #         sleep(0.5)
    #         mc.stop()

              
        if choice in ['q', 'Q']  :
            break
        
        
if __name__ == "__main__":
    main()
              
    

        
        
        
        
        
        