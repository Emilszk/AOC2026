import re
from common import read_input

def parse(text):
    seed = re.search(r'Seed:\s*(\S+)', text)[1]
    start = int(re.search(r'start:\s*(\d+)', text)[1])
    length = int(re.search(r'length:\s*(\d+)', text)[1])
    return seed, start, length

def password(seed, start, length):
    """L(n) = len(seed) + n(n+1)/2 is the length after step n. A letter at index i >= len(seed)
    was appended in step n (L(n-1) <= i < L(n)) as the k-th copied letter, k = i - L(n-1),
    which is a copy of index (n-1) + (n-1-k). Follow that chain back into the seed."""
    from math import isqrt
    s0 = len(seed)
    L = lambda n: s0 + n * (n + 1) // 2
    def step_of(i):
        n = max(1, (isqrt(8 * (i - s0) + 1) - 1) // 2)
        while L(n) <= i: n += 1
        while n > 1 and L(n - 1) > i: n -= 1
        return n
    def char(i):  # 0-indexed
        while i >= s0:
            n = step_of(i)
            k = i - L(n - 1)
            i = (n - 1) + (n - 1 - k)
        return seed[i]
    return ''.join(char(i) for i in range(start - 1, start - 1 + length))

def part1(text):
    return password(*parse(text))

def part2(text):
    seed, start, length = parse(text)
    return password(seed, start + 100000000000000, length)

if __name__ == "__main__":
    t = read_input(8)
    print(part1(t)); print(part2(t))
