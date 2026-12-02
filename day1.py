from math import prod

ids = {}
with open("day1.in", "r") as input_file:
    for line in input_file:
        element = int(line.strip())
        if element in ids:
            ids[element] += 1
        else:
            ids[element] = 1

sorted_ids = sorted(ids, key=ids.get, reverse=True)
top_3 = sorted_ids[:3]
print(f"Top 3 IDs: {top_3}")
print(f"Solution 1: {prod(top_3)}")

bot_3 = sorted_ids[-3:]
print(f"Bottom 3 IDs: {bot_3}")
print(f"Solution 1: {prod(bot_3)}")
