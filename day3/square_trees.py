import sys

def open_input():
    filename = "input.txt"
    if TESTDATA:
        filename = "input_" + TESTDATA + ".txt"
    file = open(filename, "r")
    data_raw = file.readlines()
    file.close()
    data = []
    for line in data_raw:
        data.append(line.strip())
    return data

TESTDATA = None
if len(sys.argv) > 1:
    TESTDATA = sys.argv[1]

data = open_input()

tree_coords = []

for y in range(0, len(data)):
    for x in range(0, len(data[0])):
        if data[y][x] == "#":
            tree_coords.append((y, x))

squares = 0
for t in range(0, len(tree_coords)):
    t_y, t_x = tree_coords[t]
    i = 1
    while t_y+i <= len(data)-1 and t_x+i <= len(data[0])-1:
        if (t_y+i, t_x+i) in tree_coords and (t_y+i, t_x) in tree_coords and (t_y, t_x+i) in tree_coords:
            squares += 1
        i += 1

print("part 1:", squares)

rotated_squares = 0
for t in range(0, len(tree_coords)):
    t_y, t_x = tree_coords[t]
    for y, x in tree_coords[t+1:]:
        if x > t_x and y >= t_y:
            y_diff = y - t_y
            x_diff = x - t_x

            tree_find_a = (y + x_diff, x - y_diff)
            tree_find_b = (y + x_diff - y_diff, x - y_diff - x_diff)

            if tree_find_a in tree_coords and tree_find_b in tree_coords:
                rotated_squares += 1

print("part 2:", rotated_squares)
