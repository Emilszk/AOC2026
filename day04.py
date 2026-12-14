lines = open("inputs/day04.txt").read().split()


def works(code, p):
    # every known colour must match the first known colour in its position mod p
    seen = {}
    for i, ch in enumerate(code):
        if ch == "?":
            continue
        if i % p in seen and seen[i % p] != ch:
            return False
        seen[i % p] = ch
    return True


def shortest(code):
    p = 1
    while not works(code, p):
        p += 1
    return p


print(sum(shortest(line) for line in lines))
print(shortest("".join(lines)))
