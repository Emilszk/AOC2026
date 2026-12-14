"""Uruchamia wszystkie dni na plikach inputs/dayNN.txt (tylko te, które istnieją)."""
import importlib, pathlib, time
from common import read_input

for d in range(1, 13):
    if not (pathlib.Path(__file__).parent / "inputs" / f"day{d:02d}.txt").exists():
        print(f"Day {d:2}: brak inputs/day{d:02d}.txt"); continue
    m = importlib.import_module(f"day{d:02d}")
    text = read_input(d)
    t = time.time()
    p1 = m.part1(text)
    p2 = m.part2(text) if hasattr(m, "part2") else "-"
    print(f"Day {d:2}: {p1}  |  {p2}   ({time.time()-t:.2f}s)")
