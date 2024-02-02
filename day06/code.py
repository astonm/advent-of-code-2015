from util import *
import aoc

submit = aoc.for_day(6)


@click.group()
def cli():
    pass


def process_line(line):
    line = line.replace("turn ", "")
    coords = ints(line)
    return line.split()[0], (coords[0], coords[1]), (coords[2], coords[3])


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    grid = defaultdict(lambda: ".")

    for cmd, p0, p1 in data:
        for y in range(p0[1], p1[1] + 1):
            for x in range(p0[0], p1[0] + 1):
                if cmd == "on":
                    grid[(x,y)] = "*"
                elif cmd == "off":
                    grid[(x,y)] = "."
                elif cmd =="toggle":
                    curr = grid[(x,y)]
                    grid[(x,y)] = "." if curr =="*" else "*"

    return submit.part(1, sum(1 for v in grid.values() if v == "*"))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    grid = defaultdict(int)

    for cmd, p0, p1 in data:
        for y in range(p0[1], p1[1] + 1):
            for x in range(p0[0], p1[0] + 1):
                if cmd == "on":
                    grid[(x,y)] += 1
                elif cmd == "off":
                    grid[(x,y)] = max(0, grid[(x,y)] - 1)
                elif cmd =="toggle":
                    grid[(x,y)] += 2

    return submit.part(2, sum(grid.values()))


if __name__ == "__main__":
    cli()
