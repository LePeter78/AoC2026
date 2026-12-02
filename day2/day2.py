# Part 1

pattern = "roygbv"
waypoint_id = 0
total = 0

with open("AoC2026\day2\program_full.txt", "r") as f:
    program = f.readline()

def inc_values(total, waypoint_id):
    total += 1
    waypoint_id += 1
    if(waypoint_id == len(pattern)):
        waypoint_id = 0
    return total, waypoint_id

for instruction in program:
    total, waypoint_id = inc_values(total, waypoint_id)
    while instruction != pattern[waypoint_id]:
        total, waypoint_id = inc_values(total, waypoint_id)

print(total)

# Part 2

pattern = "rvbgyo"
last_letter_id = 5

while program.count(pattern[last_letter_id]) == 0:
    last_letter_id -= 1

print(len(program) * len(pattern) - last_letter_id)