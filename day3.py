def in_range(map, x,y):
    return x >= 0 and x < len(map[0]) and y >= 0 and y < len(map)

def main(input):
    map = [list(line) for line in input.splitlines()]
    width, height = len(map[0]), len(map)
    square_count = 0
    for row in range(height):
        for col in range(width):
            if map[row][col] != "#":
                continue
            for i in range(col+1, width):
                offset = i - col
                if map[row][i] == "#" and in_range(map, col, row + offset):
                    if map[row + offset][col] == "#" and map[row + offset][col + offset] == "#":
                        square_count += 1
    print(f"Part 1: {square_count}")

    tree_lst = []
    squares = set()
    for row in range(height):
        for col in range(width):
            if map[row][col] == "#":
                tree_lst.append([row, col])
    for i in range(len(tree_lst)-3):
        first = tree_lst[i]
        for j in range(i + 1, len(tree_lst)):
            second = tree_lst[j]
            diff = [second[0] - first[0], second[1] - first[1]]
            third_corners = [[diff[1], -1 * diff[0]], [-1 * diff[1], diff[0]]]
            for corner in third_corners:
                third = [first[0]+corner[0], first[1]+corner[1]]
                fourth = [first[0]+corner[0]+diff[0], first[1]+corner[1]+diff[1]]
                if (in_range(map, third[0], third[1]) and in_range(map, fourth[0], fourth[1])
                        and map[third[0]][third[1]] == "#" and map[fourth[0]][fourth[1]] == "#"):
                    squares.add(str(sorted([first, second, third, fourth])))
    print(f"Part 2: {len(squares)}")


with open('inputs/day3', 'r') as file:
    main(file.read())