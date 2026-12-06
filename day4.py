def find_instruction(line):
    line = list(line)
    num_colors = len(set(line)) - 1 if "?" in set(line) else len(set(line))
    if num_colors <= 1:
        return 1
    instruction = line[:num_colors]
    pointer = len(instruction)
    while pointer < len(line):
        color_instr = instruction[pointer % len(instruction)]
        if line[pointer] == "?" or color_instr == line[pointer]:
            pointer += 1
            continue
        if color_instr == "?":
            instruction[pointer % len(instruction)] = line[pointer]
            pointer += 1
        else:
            instruction = line[:len(instruction) + 1]
            pointer = len(instruction)
    return len(instruction)

def main(input):
    part1_total = 0
    for line in input.splitlines():
        part1_total += find_instruction(line)
    print(f"Part 1: {part1_total}\nPart 2: {find_instruction(input.replace("\n",""))}")


with open('inputs/day4', 'r') as file:
    main(file.read())