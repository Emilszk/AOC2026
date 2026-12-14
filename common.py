import sys, pathlib

def read_input(day):
    p = pathlib.Path(__file__).parent / "inputs" / f"day{day:02d}.txt"
    if len(sys.argv) > 1:
        p = pathlib.Path(sys.argv[1])
    return p.read_text().rstrip("\n")
