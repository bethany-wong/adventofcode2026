import math

def find_letter(seed, index):
    n = math.ceil((-1+math.sqrt(8*index-8*len(seed)-1))/2) # last generated in step n
    start_range = len(seed)+((n-1)*n)/2
    dist2last = start_range+n-1-(index-1) # which is the same as distance to start of copied string
    last_index = int(n-1+dist2last)
    if last_index >= len(seed):
        return find_letter(seed, last_index+1)
    return seed[last_index]

def main(input):
    seed = input.splitlines()[0].split(": ")[1]
    pwd_start = int(input.splitlines()[1].split(": ")[1])
    pwd_len = int(input.splitlines()[2].split(": ")[1])

    print(f"Part 1: {"".join(find_letter(seed, i) for i in range(pwd_start, pwd_start + pwd_len))}")
    print(f"Part 2: {"".join(find_letter(seed, i) for i in range(pwd_start+100000000000000, pwd_start+100000000000000+pwd_len))}")

with open('inputs/day8', 'r') as file:
    main(file.read())