from advent_of_code import helpers

def move_robot(waypoint_seq: str):
    waypoints = "roygbv" * len(waypoint_seq)
    current_pos = 0

    for next_waypoint in waypoint_seq:
        current_pos = waypoints.find(next_waypoint, current_pos+1)

    return current_pos

def get_char_seq(input: str, char: str):
    return char * input.count(char)

# Part 1: What distance does the program cause the robot to travel?
input = helpers.load_input_line("day02.txt", 2026)
print("Part 1 answer: ", move_robot(input))

# Part 2: What distance does the rearranged program cause the robot to travel?
input_perm = ""
input_perm += get_char_seq(input, "r")
input_perm += get_char_seq(input, "v")
input_perm += get_char_seq(input, "b")
input_perm += get_char_seq(input, "g")
input_perm += get_char_seq(input, "y")
input_perm += get_char_seq(input, "o")
print("Part 2 answer: ", move_robot(input_perm))