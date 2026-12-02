import sys

def open_input():
    filename = "input.txt"
    if TESTDATA:
        filename = "input_" + TESTDATA + ".txt"
    file = open(filename, "r")
    data_raw = file.readlines()
    file.close()
    return data_raw

TESTDATA = None
if len(sys.argv) > 1:
    TESTDATA = sys.argv[1]

def calculate_distance(waypoints):
    travelled = 0
    for i in range(0, len(waypoints)-1):
        travelled += distances[waypoints[i:i+2]]
    return travelled

# part 2 only
def rearrange_waypoints(waypoints):
    lookup = "oygbvr" # "r" is last as robot starts at "r"
    return "".join(sorted(waypoints, key = lambda x : lookup.index(x), reverse=True))
assert rearrange_waypoints("rybryb") == "rrbbyy"
assert rearrange_waypoints("vrvbvg") == "rvvvbg"

waypoint_labels = ["r", "o", "y", "g", "b", "v"]
distances = {}
for i in range(0, 6):
    dist = 1
    start = waypoint_labels[0]
    waypoint_labels = waypoint_labels[1:] + [start]
    for waypoint_label in waypoint_labels:
        distances[start + waypoint_label] = dist
        dist += 1

# robot starts at "r"
part_1_data = "r" + open_input()[0]

print("part 1:", calculate_distance(part_1_data))
assert calculate_distance(part_1_data) == 16 if TESTDATA else True

part_2_data = "r" + rearrange_waypoints(open_input()[0])

print("part 2:", calculate_distance(part_2_data))
