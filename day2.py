waypoints = ["r","o","y","g","b","v"]

def calculate_dist(current, next):
    if next > current:
        return next - current
    return len(waypoints) - (current - next)

def main(program):
    total_distance, current = 0, 0
    for element in list(program):
        next = waypoints.index(element)
        total_distance += calculate_dist(current, next)
        current = next
    print(f"Part 1: {total_distance}")

    program_dict = {}
    for element in list(program):
        program_dict[element] = program_dict.get(element, 0) + 1
    total_distance, current = 0, 0
    while program_dict:
        max_dist, max_color = 0, ""
        for key in program_dict.keys():
            dist = calculate_dist(current, waypoints.index(key))
            if dist > max_dist:
                max_dist, max_color = dist, key
        total_distance += max_dist + len(waypoints) * (program_dict[max_color] - 1)
        del program_dict[max_color]
        current = waypoints.index(max_color)
    print(f"Part 2: {total_distance}")


with open('inputs/day2', 'r') as file:
    main(file.read())