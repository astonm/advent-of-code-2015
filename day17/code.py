from util import *
import aoc

submit = aoc.for_day(17)


@click.group()
def cli():
    pass


def process_line(line):
    return int(line)


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    target = 25 if 'ex' in input.name else 150
    return submit.part(1, sum(1 for s in subsets(data) if sum(s) == target))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    target = 25 if 'ex' in input.name else 150

    res = [(sum(s), len(s)) for s in subsets(data) if sum(s) == target]
    res.sort()

    return submit.part(2, sum(1 for r in res if r == res[0]))

def subsets(l):
    if len(l) == 0:
        yield []
        return

    for subset in subsets(l[1:]):
        yield [l[0]] + subset # with
        yield subset # and without

if __name__ == "__main__":
    cli()
