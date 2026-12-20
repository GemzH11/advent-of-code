import math
from collections import Counter

from advent_of_code import helpers

input = helpers.load_input_list_int("day01.txt", 2026)
sorted = Counter(input).most_common()

# Part 1: multiply together the three IDs which appear most often
top_three_counts = [item1 for item1, count1 in sorted[:3]]
print("Part 1 answer:", math.prod(top_three_counts))

# Part 2: multiple together the three least common IDs
least_three_counts = [item2 for item2, count2 in sorted[:-4:-1]]
print("Part 2 answer:", math.prod(least_three_counts))
