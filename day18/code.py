from util import *
import aoc

submit = aoc.for_day(18)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    grid = Grid.from_string(input.read())
    steps = 4 if "ex" in input.name else 100

    for step in range(steps):
        grid = run_step(grid)

    return submit.part(1, sum(1 for v in grid.walk_values() if v == "#"))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    grid = Grid.from_string(input.read())
    for x in (0, grid.width - 1):
        for y in (0, grid.height - 1):
            grid.set((x,y), "#")

    steps = 5 if "ex" in input.name else 100

    for step in range(steps):
        grid = run_step(grid, stuck_corners=True)

    return submit.part(2, sum(1 for v in grid.walk_values() if v == "#"))

def run_step(grid, stuck_corners=False):
    out = grid.copy()
    for p, v in grid.walk():
        n_on = sum(grid.get(q) == "#" for q in grid.neighbors(p, diags=True))
        if v == "#":
            out.set(p, "#" if n_on in (2,3) else ".")
        else:
            out.set(p, "#" if n_on == 3 else ".")

    if stuck_corners:
        for x in (0, grid.width - 1):
            for y in (0, grid.height - 1):
                out.set((x,y), "#")

    return out

if __name__ == "__main__":
    cli()
