from common import read_input

def min_period(s):
    for p in range(1, len(s) + 1):
        ok = True
        for r in range(p):
            known = {c for c in s[r::p] if c != '?'}
            if len(known) > 1:
                ok = False; break
        if ok:
            return p
    return max(1, len(s))

def part1(text):
    return sum(min_period(l.strip()) for l in text.splitlines() if l.strip())

def bad_differences(s):
    """bad[d] > 0 iff there are known letters a != b with s[i] = a, s[i+d] = b."""
    import numpy as np
    n = len(s)
    size = 1 << (2 * n).bit_length()
    def corr(x):
        f = np.fft.rfft(x, size)
        return np.rint(np.fft.irfft(f * np.conj(f), size)[:n]).astype(np.int64)
    known = np.array([c != '?' for c in s], dtype=float)
    bad = corr(known)
    for c in set(s) - {'?'}:
        bad -= corr(np.array([ch == c for ch in s], dtype=float))
    return bad

def part2(text):
    s = ''.join(text.split())
    bad = bad_differences(s)
    n = len(s)
    for p in range(1, n + 1):
        if not any(bad[d] > 0 for d in range(p, n, p)):
            return p

if __name__ == "__main__":
    t = read_input(4)
    print(part1(t)); print(part2(t))
