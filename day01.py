from collections import Counter
from math import prod
from common import read_input

def part1(text):
    c = Counter(int(x) for x in text.split())
    return prod(k for k, _ in c.most_common(3))

def part2(text):
    c = Counter(int(x) for x in text.split())
    return prod(k for k, _ in sorted(c.items(), key=lambda kv: kv[1])[:3])

if __name__ == "__main__":
    t = read_input(1)
    print(part1(t)); print(part2(t))
