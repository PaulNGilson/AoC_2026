import sys
from collections import defaultdict
from functools import reduce
import operator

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

crates = defaultdict(int)
for crate in data:
    crates[crate] += 1

most_common = sorted(crates.items(), key=lambda item: item[1], reverse=True)[:3]
most_common_prod = reduce(operator.mul, (int(x[0]) for x in most_common), 1)

least_common = sorted(crates.items(), key=lambda item: item[1], reverse=True)[-3:]
least_common_prod = reduce(operator.mul, (int(x[0]) for x in least_common), 1)

print("part 1:", most_common_prod)
print("part 2:", least_common_prod)

assert most_common_prod == 186276 if TESTDATA else True
assert least_common_prod == 193050 if TESTDATA else True