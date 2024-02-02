from util import *
import aoc

submit = aoc.for_day(3)


@click.group()
def cli():
    pass


def process_line(line):
    return line

DIRS = {
    "^": (0, -1),
    "v": (0, +1),
    "<": (-1, 0),
    ">": (+1, 0),
}
@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]

    touched = set()
    for line in data:
        touched = walk_houses(line)
        if len(data) > 1:
            print(len(touched))

    return submit.part(1, len(touched))

def walk_houses(path):
    p = (0,0)
    touched = {p}
    for dir in path:
        d = DIRS[dir]
        p = p[0] + d[0], p[1] + d[1]
        touched.add(p)
    return touched

@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]

    t1, t2 = set(), set()
    for line in data:
        t1 = walk_houses(line[0::2])
        t2 = walk_houses(line[1::2])
        if len(data) > 1:
            print(len(t1 | t2))

    return submit.part(2, len(t1 | t2))


if __name__ == "__main__":
    cli()
