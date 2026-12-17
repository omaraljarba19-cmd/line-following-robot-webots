"""Line-Following Mobile Robot Controller for Webots (e-puck).

Student: Omar Hashem Al-Jarba
"""

from controller import Robot


def main():
    robot = Robot()
    timestep = int(robot.getBasicTimeStep())

    # Initialize wheel motors
    left_motor = robot.getDevice("left wheel motor")
    right_motor = robot.getDevice("right wheel motor")
    left_motor.setPosition(float("inf"))
    right_motor.setPosition(float("inf"))
    left_motor.setVelocity(0.0)
    right_motor.setVelocity(0.0)

    # Initialize ground sensors: gs0 (left), gs1 (center), gs2 (right)
    gs = []
    for name in ["gs0", "gs1", "gs2"]:
        sensor = robot.getDevice(name)
        sensor.enable(timestep)
        gs.append(sensor)

    max_speed = 4.5
    threshold = 600.0  # Below 600 indicates dark line
    last_turn = "straight"

    while robot.step(timestep) != -1:
        left_val = gs[0].getValue()
        center_val = gs[1].getValue()
        right_val = gs[2].getValue()

        left_on_line = left_val < threshold
        center_on_line = center_val < threshold
        right_on_line = right_val < threshold

        if left_on_line and not right_on_line:
            # Line is to the left -> steer left
            left_speed = max_speed * 0.2
            right_speed = max_speed
            last_turn = "left"
        elif right_on_line and not left_on_line:
            # Line is to the right -> steer right
            left_speed = max_speed
            right_speed = max_speed * 0.2
            last_turn = "right"
        elif center_on_line:
            # Centered on the line -> drive straight
            left_speed = max_speed
            right_speed = max_speed
            last_turn = "straight"
        else:
            # Line temporarily lost -> turn toward last known direction
            if last_turn == "left":
                left_speed = -max_speed * 0.3
                right_speed = max_speed * 0.6
            elif last_turn == "right":
                left_speed = max_speed * 0.6
                right_speed = -max_speed * 0.3
            else:
                left_speed = max_speed * 0.5
                right_speed = max_speed * 0.5

        left_motor.setVelocity(left_speed)
        right_motor.setVelocity(right_speed)


if __name__ == "__main__":
    main()
