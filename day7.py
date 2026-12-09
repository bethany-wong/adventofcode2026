def main(input):
    instructions = {}
    locations = {}
    for line in input.splitlines():
        if " is at " in line:
            locations[line.split(" ")[0]] = [int(i) for i in line.split(" ")[-1].split(",")]
        elif " is between " in line:
            instructions[line.split(" is between ")[0]] = ["between", line.split(" is between ")[1].split(" and ")]
        elif " is " in line and " from " in line:
            instructions[line.split(" ")[0]] = ["from", line.split(" ")[-1], [int(i) for i in line.split(" is ")[1].split(" from ")[0].split(",")]]
            instructions[line.split(" ")[-1]] = ["from", line.split(" ")[0], [-1*int(i) for i in line.split(" is ")[1].split(" from ")[0].split(",")]]

    while "SHOVEL" not in locations:
        unknowns = set()
        to_be_removed = []
        for i in instructions:
            if instructions[i][0] == "from" and not instructions[i][1] in locations:
                unknowns.add(instructions[i][1])
            elif instructions[i][0] == "between":
                if not instructions[i][1][0] in locations:
                    unknowns.add(instructions[i][1][0])
                if not instructions[i][1][1] in locations:
                    unknowns.add(instructions[i][1][1])
            if instructions[i][0] == "from" and instructions[i][1] in locations:
                locations[i] = locations[instructions[i][1]]
                locations[i][0] += instructions[i][2][0]
                locations[i][1] += instructions[i][2][1]
                to_be_removed.append(i)
            elif instructions[i][0] == "between" and instructions[i][1][0] in locations and instructions[i][1][1] in locations:
                locations[i] = locations[instructions[i][1][0]]
                locations[i][0] += 1/2*(locations[instructions[i][1][1]][0] - locations[instructions[i][1][0]][0])
                locations[i][1] += 1/2*(locations[instructions[i][1][1]][1] - locations[instructions[i][1][0]][1])
                to_be_removed.append(i)
        for i in to_be_removed:
            del instructions[i]
    print(f"Part 1: {locations["SHOVEL"]}")
    print(f"Part 2: {locations.get("X", "X not found")}")

with open('inputs/day7', 'r') as file:
    main(file.read())