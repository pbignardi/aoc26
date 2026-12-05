import re
from collections import deque
from functools import cache
from itertools import product

with open("day5.in", "r") as f:
    data = f.read().split(" ")


@cache
def append(a):
    return lambda num: num * 10 + a


@cache
def multiply(a):
    return lambda num: num * a


@cache
def divide(a):
    return lambda num: num // a


@cache
def bksp():
    return lambda num: num // 10


@cache
def octal():
    return lambda num: int(oct(num)[2:])


@cache
def replace(a, b):
    return lambda num: int(str(num).replace(str(a), str(b)))


# parse commands
commands = {}
for d in data:
    d = d.strip()
    if "->" in d:
        a, b = re.findall(r"\[(\d)->(\d)\]", d)[0]
        button = replace(int(a), int(b))
    elif "*" in d:
        button = multiply(int(re.findall(r"\[\*(\d)\]", d)[0]))
    elif "/" in d:
        button = divide(int(re.findall(r"\[/(\d)\]", d)[0]))
    elif "oct" in d:
        button = octal()
    elif "bksp" in d:
        button = bksp()
    else:
        button = append(int(re.findall(r"\[(\d)\]", d)[0]))

    commands[button] = d


# part 1 - first try, did it by brute force
numbers = set()
numbers.add(0)

for cmds in product(*[commands for _ in range(3)]):
    # a bit of pruning never hurts :)
    if any(c in commands[cmds[0]] for c in ["*", "/", "oct", "bksp"]):
        continue

    num = 0

    for c in cmds:
        num = c(num)
        numbers.add(num)

print(f"Solution part 1: {sum(numbers)}")

# part 1 revisited (after seeing part 2...)
# perform bfs on the tree
visited = {0}
# element on the stack is (depth, number)
stack = deque([(0, 0)])
while stack:
    depth, num = stack.popleft()
    # stop of current state has been achieved with 3 presses
    if depth == 3:
        continue

    for c in commands:
        child = c(num)

        if child not in visited:
            visited.add(child)
            stack.append((depth + 1, child))

print(f"Solution of part 1 (revisited): {sum(visited)}")

# part 2
# iterate over the tree, and skip children whose number has more than 4 digits
visited = {0}
stack = deque([(0, 0)])
while stack:
    depth, node = stack.popleft()
    for c in commands:
        child = c(node)

        # child has more than 4 digits, toss it
        if child > 9999:
            continue

        if child not in visited:
            visited.add(child)
            stack.append((depth + 1, child))


print(f"Solution of part 2: {sum(visited)}")
