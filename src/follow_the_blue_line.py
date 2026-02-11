"""
Follow the blue tape!

Algo:

* If neither sensor sees blue -> assume blue between lines and drive straight (not perfect, but a start)
* If left sensor sees blue -> drifting to the right, steer left
* If right sensor sees blue -> drifting to the left, steer right
* If no blue for awhile -> likely lost the line, spin for bit, but likely lost at this point

"""

import color
import color_sensor
import motor_pair
import runloop

from hub import port


# Set the hardware to constant variables
REAR_WHEELS = motor_pair.PAIR_1    # which motor pair slot to use
LEFT_SENSOR = port.A                # left color sensor port
RIGHT_SENSOR = port.E            # right color sensor port
LEFT_MOTOR = port.D                # left drive wheel
RIGHT_MOTOR = port.C                # right drive wheel

# General config
SPEED = 200            # normal driving speed (degrees/sec)
TURN_SPEED = 150        # speed when correcting left/right
SPIN_SPEED = 120        # speed when searching for lost line
LOOP_DELAY = 10        # milliseconds between each sensor check
LOST_LIMIT = 80        # how many loops with no blue before we stop

# Hook up the motors as a pair
# This handles one of the motors being reversed, so we can just
# give positive speeds to both and it will work
motor_pair.pair(REAR_WHEELS, LEFT_MOTOR, RIGHT_MOTOR)
print("Motors paired. Starting line follower...")


def sees_blue(sensor_port: int):
    """Check if a sensor sees blue tape. Returns True or False."""
    return color_sensor.color(sensor_port) is color.BLUE


async def search_for_line(last_dir: int):
    """Spin in place to find the blue line again.

    last_dir remembers which way we last turned:
    -1 = we were going left, so spin left first
    1 = we were going right, so spin right first

    The robot spins one direction, and if it doesn't find blue
    after a full circle, it tries the other direction.
    """
    if last_dir == -1:
        d = "left"
    else:
        d = "right"
    print("SEARCH: spinning " + d + " first")

    # Set spin direction based on last known turn
    # left spin = left wheel backward, right wheel forward
    # right spin = left wheel forward, right wheel backward
    left_vel = -SPIN_SPEED * last_dir
    right_vel = SPIN_SPEED * last_dir

    # Spin and keep checking for blue
    motor_pair.move_tank(REAR_WHEELS, left_vel, right_vel)
    for _ in range(300):
        if sees_blue(LEFT_SENSOR) or sees_blue(RIGHT_SENSOR):
            print("SEARCH: found line!")
            return
        await runloop.sleep_ms(LOOP_DELAY)

    print("SEARCH: not found, reversing spin")
    motor_pair.move_tank(REAR_WHEELS, -left_vel, -right_vel)
    for _ in range(600):
        if sees_blue(LEFT_SENSOR) or sees_blue(RIGHT_SENSOR):
            print("SEARCH: found line!")
            return
        await runloop.sleep_ms(LOOP_DELAY)

    print("SEARCH: gave up, stopping")
    motor_pair.stop(REAR_WHEELS)


async def main():
    """Main loop: read sensors and steer to stay on the blue line."""

    # Remember which way we last turned so search knows
    # which direction to spin first (-1 = left, 1 = right)
    last_dir = 1

    # Count how many loops in a row NEITHER sensor sees blue.
    # A small count is normal (line is centered between sensors).
    # A big count means we probably drove off the line.
    lost_count = 0

    while True:
        # Read both sensors
        left = sees_blue(LEFT_SENSOR)
        right = sees_blue(RIGHT_SENSOR)

        if left:
            # LEFT sensor sees blue -> we've drifted too far right
            # Slow the left wheel to steer back left
            print("<< LEFT")
            # note: the `//` division is a trick to always return an integer vs. float
            #       lego doesn't seem to like floats :(
            motor_pair.move_tank(REAR_WHEELS, TURN_SPEED // 3, TURN_SPEED)
            last_dir = -1
            # if we made it here, we found the line, so reset counter
            lost_count = 0

        elif right:
            # RIGHT sensor sees blue -> we've drifted too far left
            # Slow the right wheel to steer back right
            print(">> RIGHT")
            motor_pair.move_tank(REAR_WHEELS, TURN_SPEED, TURN_SPEED // 3)
            last_dir = 1
            lost_count = 0

        else:
            # NEITHER sensor sees blue
            lost_count = lost_count + 1

            if lost_count < LOST_LIMIT:
                # Probably fine — line is centered between sensors
                # Keep driving straight
                motor_pair.move_tank(REAR_WHEELS, SPEED, SPEED)
            else:
                # Too long without seeing blue — we lost the line!
                # Stop and spin to search for it
                print("!! LOST (count=" + str(lost_count) + ")")
                motor_pair.stop(REAR_WHEELS)
                await search_for_line(last_dir)
                lost_count = 0

        # Small pause so we don't overload the Hub
        await runloop.sleep_ms(LOOP_DELAY)


# GO GO GO!
runloop.run(main())
