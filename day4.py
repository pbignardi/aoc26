with open("day4.in", "r") as f:
    lines = f.readlines()

lines = list(map(str.strip, lines))


def test_candidate(line):
    for l in range(1, len(line) + 1):
        template = [None for _ in range(l)]
        for k, c in enumerate(line):
            # skip ? because they do not constrain the problem
            if c == "?":
                continue

            temp_id = k % l

            # record the character if the template is empty
            if not template[temp_id]:
                template[temp_id] = c

            # if character recorded matches the current one then continue
            elif template[temp_id] == c:
                continue

            # else we found an incompatibility
            else:
                break

        else:
            # if we reached the end of the loop, template lenght is valid
            return l


print(f"Part 1 solution: {sum(map(test_candidate, lines))}")

print(f"Part 2 solution: {test_candidate(''.join(lines))}")
