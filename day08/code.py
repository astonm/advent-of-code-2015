from util import *
import aoc

submit = aoc.for_day(8)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    s = 0
    for line in data:
        n_skipped = 2 # start and end
        chars = iter(line)
        for c in chars:
            if c == "\\":
                c = next(chars)
                if c == "x":
                    dd = next(chars), next(chars)
                    n_skipped += 3
                else:
                    n_skipped += 1

        s += n_skipped
    return submit.part(1, s)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    s = 0
    for line in data:
        s += 2 + line.count("\"") + line.count("\\")
    return submit.part(2, s)

if __name__ == "__main__":
    cli()
