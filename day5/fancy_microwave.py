import sys
import math
import itertools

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

data = open_input()[0].split(" ")

def append_num(v, button):
    if v == 0:
        return int(button)
    return int(str(v) + button)
assert append_num(0, '3') == 3 if TESTDATA else True
assert append_num(3, '4') == 34 if TESTDATA else True

def multiply_num(v, button):
    return v * int(button.lstrip("*"))
assert multiply_num(0, '*11') == 0 if TESTDATA else True
assert multiply_num(123, '*11') == 1353 if TESTDATA else True

def divide_num(v, button):
    return math.floor(v / int(button.lstrip("/")))
assert divide_num(118, '/7') == 16 if TESTDATA else True

def replace_num(v, button):
    n_from, n_to = button.split("->")
    v_new = ""
    for d in str(v):
        if d == n_from:
            v_new += n_to
        else:
            v_new += d
    return int(v_new)
assert replace_num(101, '1->8') == 808 if TESTDATA else True

def octal_num(v, _):
    return int(oct(v)[2:])
assert octal_num(123, 'oct') == 173 if TESTDATA else True

def bksp_num(v, _):
    if len(str(v)) == 1:
        return 0
    return int(str(v)[:-1])
assert bksp_num(26, 'bksp') == 2 if TESTDATA else True
assert bksp_num(2, 'bksp') == 0 if TESTDATA else True

def press_button(display, button):
    if "*" in button:
        return multiply_num(display, button)
    elif "/" in button:
        return divide_num(display, button)
    elif "->" in button:
        return replace_num(display, button)
    elif button == "oct":
        return octal_num(display, button)
    elif button == "bksp":
        return bksp_num(display, button)
    else:
        return append_num(display, button)

buttons = []
for button_str in data:
    buttons.append(button_str[1:-1])

sequences = list(itertools.product(buttons, repeat=3)) + list(itertools.product(buttons, repeat=2)) + list(itertools.product(buttons, repeat=1))
possible_timings = [0]
for s in sequences:
    display = 0
    for button in s:
        display = press_button(display, button)
    possible_timings.append(display)

print("part 1:", sum(set(possible_timings)))

reached = {0: buttons.copy()}
concluded = []
while reached:
    display = list(reached.keys())[0]
    button = reached[display].pop()
    if reached[display] == []:
        del reached[display]
        concluded.append(display)
    new_display = press_button(display, button)
    if new_display not in reached.keys() and new_display not in concluded and new_display < 10000:
        reached[new_display] = buttons.copy()

print("part 2:", sum(concluded))
