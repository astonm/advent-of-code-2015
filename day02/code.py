from util import *
import aoc

submit = aoc.for_day(2)


@click.group()
def cli():
    pass


def process_line(line):
    return ints(line)

@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]

    s = 0
    for line in data:
        p = paper_needed(line)
        print(p)
        s += p
    return submit.part(1, s)


def paper_needed(dims):
    prods = [x*y for (x,y) in combinations(dims, 2)]
    return 2*sum(prods) + min(prods)

@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]

    s = 0
    for line in data:
        p = ribbon_needed(line)
        print(p)
        s += p

    return submit.part(2, s)

def ribbon_needed(dims):
    perims = [2*(x+y) for (x,y) in combinations(dims, 2)]
    return min(perims) + prod(dims)

if __name__ == "__main__":
    cli()
