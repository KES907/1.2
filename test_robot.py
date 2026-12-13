import time
import random

robot_name = "robot_1"
battery = 100.0
pos = 0.0
running = True
obstacle_pos = 6.0           #new parameter
print(robot_name)

def move(current_pos,speed):
    noise = random.uniform(-0.1,0.1)
    dist = speed + noise
    actual_pos = current_pos + dist
    return actual_pos

print(f"[{robot_name}] System booting")

while running:
    if battery < 20:
        print("low battery! system shutdown")
        running = False
        break
        
    if (obstacle_pos - pos) <= 0.5:        #Obstacle avoidance detection
        print(f"[WARNING] Obstacle detected ahead! Obstacle pos: {obstacle_pos}m, Current pos: {pos:.2f}m. Emergency stop!")
        running = False
        break

    pos = move(pos,1.5)
    battery = battery - 5.0

    track_length = 20          #Visual output
    robot_idx = int(pos*2)
    obs_idx = int(obstacle_pos*2)

    visual_track = ["-"] * track_length
    if obs_idx < track_length:
        visual_track[obs_idx] = "X"        #X stands for obstacles
    if robot_idx < track_length:
        visual_track[robot_idx] = "R"      #R stands for robot
    visual_str = "".join(visual_track)

    print(f"Status: Moving | Pos: {pos:.2f}m | Battery: {battery}%")
    print(f"Visual: [{visual_str}]")
    print("-"*40)              #Add dividing line

    time.sleep(1.0)
print("system shutdown")
