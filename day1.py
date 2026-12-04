import math

def main(input):
    counts = {}
    for line in input.splitlines():
        id = int(line)
        counts[id] = counts.get(id,0) + 1
    most_freq_3 = sorted(counts, key=counts.get)[-3:]
    least_freq_3 = sorted(counts, key=counts.get)[:3]
    print(f"part 1: {math.prod(most_freq_3)}\npart 2: {math.prod(least_freq_3)}")

with open('inputs/day1', 'r') as file:
    main(file.read())