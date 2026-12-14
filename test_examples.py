import day01, day02, day03, day04, day05, day06, day07, day08, day09, day11
ok = lambda a, b: print("OK " if a == b else "FAIL", a, b)
ok(day01.part1("57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76"), 186276)
for p, v in [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]: ok(day02.part1(p), v)
maps3 = """#...#
.....
.....
.....
#...#|.#..#
.....
.....
.#..#
.....|.....
.....
.##..
.##..
.....|#.###
.##.#
##.##
.#.#.
.##.#|#..#
.##.
.##.
#..#|#...#
.....
..#.#
.....
#.#.#|#...#..
.......
..#...#
.......
#...#..
.......
..#...#|.##..
.##.#
.....
#.##.
..##.|#.#.#
.....
#.#.#
.....
#.#.#|#####
#####
#####
#####
#####"""
for m, v in zip(maps3.split('|'), [1]*4 + [2]*4 + [5, 30]): ok(day03.part1(m), v)
ok(day04.part1("rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???"), 16)
ok(day05.part1("[9] [*9] [/2] [1->9] [oct] [bksp]"), 4268)
ok(day06.part1("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"), '6')
ok(day07.part1("""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""), "10185,13797")
ok(day08.part1("Seed: abcde\nPassword start: 60\nPassword length: 8"), "dceacbed")
ok(day09.part1("...#..\n......\nF...F.\nL..7..\n......\n...#.."), 290521)
ok(day09.part1("F-7\n|#|\nL-J"), 50104)
big = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
ok(day09.part1(big), 1853455)
print('\n'.join(day09.solve(big.splitlines())[1]))
ok(day11.part1("""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""), 3545)
import day10, day12
ex10 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
ok(day10.part1(ex10), 48384)
ex12 = open(__import__('pathlib').Path(__file__).parent / "day12_example.txt").read()
ok(day12.left_right(day12.parse(ex12), 'T', 0), 40)
ok(day12.part1(ex12), 19472200)
# ---- part 2 ----
ok(day01.part2("57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76"), 193050)
for p, v in [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]: ok(day02.part2(p), v)
maps3b = ["#...#\n.....\n.....\n.....\n#...#", ".#...\n....#\n.....\n#....\n...#.", "..#..\n.....\n#...#\n.....\n..#..",
          "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
          "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
          "#.###\n.##.#\n##.##\n.#.#.\n.##.#", "\n".join(["#######"] * 7)]
for m, v in zip(maps3b, [1, 1, 1, 1, 6, 6, 5, 196]): ok(day03.part2(m), v)
ok(day04.part2("rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r"), 16)
ok(day05.part2("[9] [*9] [/2] [1->9] [oct] [bksp]"), 35332647)
ok(day08.part1("Seed: abcde\nPassword start: 60\nPassword length: 8"), "dceacbed")
ok(day08.part2("Seed: abcde\nPassword start: 60\nPassword length: 8"), "edebcaac")
ok(day11.part2("""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""), 40)
ok(day06.part2("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3", (("1", (11, 20)), ("2", (10, 22)), ("3", (12, 20))), "7"), "12,22")
ok(day09.part2("...#..\n......\nF...F.\nL..7..\n......\n...#.."), 662985)
ok(day09.part2(big), 2663193)
ok([day10.broadcast_min(r) for r in ex10.split("\n\n")], [21, 16, 34])
