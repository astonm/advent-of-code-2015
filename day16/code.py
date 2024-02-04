from util import *
import aoc

submit = aoc.for_day(16)


@click.group()
def cli():
    pass


def process_line(line):
    attrs = line.split(": ", 1)[1]
    attrs = [parse("{}: {:d}", attr) for attr in attrs.split(", ")]
    return dict(attrs)

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    for sue, attrs in enumerate(data, 1):
        if all(k not in attrs or attrs[k] == v for (k,v) in TARGET.items()):
            return submit.part(1, sue)

@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    op = defaultdict(lambda: lambda x, y: x == y)
    op["cats"] = op["trees"] = lambda x, y: x > y
    op["pomeranians"] = op["goldfish"] = lambda x, y: x < y

    data = [process_line(l) for l in read_file(input)]
    for sue, attrs in enumerate(data, 1):
        if all(k not in attrs or op[k](attrs[k], v) for (k,v) in TARGET.items()):
            return submit.part(2, sue)


if __name__ == "__main__":
    cli()
