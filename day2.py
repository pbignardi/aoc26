from itertools import cycle, permutations


def first_true(iterable, default=False, pred=None):
    return next(filter(pred, iterable), default)


with open("day2.in") as f:
    program = "".join(f.read().splitlines())


def count_steps(program):
    colors = enumerate(cycle("roygbv"))
    next(colors)

    length = 0
    for c in program:

        def pred(x):
            return x[1] == c

        # go to the next color in the cycle, so we don't get stuck on the same color
        # next(colors)

        # find the first color that matches the current character
        found = first_true(colors, pred=pred)
        if found:
            length = found[0]

    return length


# part 1
print(f"Part 1: {count_steps(program)}")

# part 2
characters = list(program)
char_counts = {c: characters.count(c) for c in set(characters)}

perms = permutations(char_counts.keys())

best_length = 0
for perm in perms:
    print(perm)
    new_prog = []

    for c in perm:
        new_prog.extend([c] * char_counts[c])

    length = count_steps("".join(new_prog))
    best_length = max(best_length, length)

print(f"Part 2: {best_length}")
