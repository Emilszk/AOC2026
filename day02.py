from common import read_input
COL = "roygbv"

def part1(text):
    pos, total = 0, 0
    for ch in text.strip():
        if ch not in COL: continue
        d = (COL.index(ch) - pos - 1) % 6 + 1
        total += d
        pos = (pos + d) % 6
    return total

def part2(text):
    from collections import Counter
    left = Counter(ch for ch in text if ch in COL)
    pos, total = 0, 0
    for _ in range(sum(left.values())):
        # the instruction with the largest distance: same colour (6), then pos-1 (5), ...
        for d in range(6, 0, -1):
            ch = COL[(pos + d) % 6]
            if left[ch]:
                left[ch] -= 1; total += d; pos = (pos + d) % 6
                break
    return total

if __name__ == "__main__":
    t = read_input(2)
    print(part1(t)); print(part2(t))
