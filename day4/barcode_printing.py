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

def calculate_length(barcode):
    attempt_length = 1
    while attempt_length < len(barcode)+1:
        buckets = []
        for _ in range(1, attempt_length+1):
            buckets.append([])
        bucket_id = 0
        for colour in barcode:
            if colour != "?":
                buckets[bucket_id].append(colour)
            bucket_id += 1
            if bucket_id == len(buckets):
                bucket_id = 0
        if max(len(set(b)) for b in buckets) <= 1:
            break
        attempt_length += 1
    return attempt_length

instructions = 0
for barcode in data:
    instructions += calculate_length(barcode)

assert instructions == 16 if TESTDATA else True
print("part 1:", instructions)

super_barcode = ""
for barcode in data:
    super_barcode += barcode

assert calculate_length(super_barcode) == 29 if TESTDATA else True
print("part 2:", calculate_length(super_barcode))
