import math

def push_button(value, buttons, push_cnt, push_total, numbers, cache):
    if push_cnt == push_total:
        return numbers
    for button in buttons:
        if value + "-" + button + "-" + str(push_cnt) in cache:
            continue
        value_next = value
        if "oct" in button:
            value_next = str(oct(int(value)))[2:]
        elif "bksp" in button:
            value_next = str(math.floor(int(value)/10))
        elif "->" in button:
            value_next = value.replace(button.split("->")[0], button.split("->")[1])
        elif len(button) > 1 and button[0] == "*":
            value_next = str(math.floor(int(value) * int(button[1:])))
        elif len(button) > 1 and button[0] == "/":
            value_next = str(math.floor(int(value)/int(button[1:])))
        else:
            value_next = value + button
        if len(value_next) > 4:
            continue
        numbers.add(int(value_next))
        push_button(value_next, buttons, push_cnt+1, push_total, numbers, cache)
        cache.add(value + "-" + button + "-" + str(push_cnt))
    return numbers


def main(input):
    buttons = [b[1:-1] for b in input.split(" ")]
    print(f"Part 1: {sum(push_button("0", buttons, 0, 3, set(), set()))}")
    print(f"Part 2: {sum(push_button("0", buttons, 0, 20, set(), set()))}")


with open('inputs/day5', 'r') as file:
    main(file.read())