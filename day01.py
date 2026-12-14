from collections import Counter

nums = [int(x) for x in open("inputs/day01.txt").read().split()]
counts = Counter(nums)
by_count = sorted(counts, key=lambda k: counts[k])

most = by_count[-3:]
least = by_count[:3]
print(most[0] * most[1] * most[2])
print(least[0] * least[1] * least[2])
