from util import *
import aoc

submit = aoc.for_day(15)


@click.group()
def cli():
    pass


def process_line(line):
    name, props = line.split(": ")
    props = [parse("{} {:d}", p) for p in props.split(", ")]
    return name, props


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = dict(process_line(l) for l in read_file(input))

    best = 0
    for split in gen_splits(list(data.keys()), 100):
        total = Counter()
        for name, n in split:
            for property, value in data[name]:
                total[property] += n * value
        score = prod(max(0,v) for (p,v) in total.items() if p != 'calories')
        best = max(best, score)
    return submit.part(1, best)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = dict(process_line(l) for l in read_file(input))

    best = 0
    for split in gen_splits(list(data.keys()), 100):
        total = Counter()
        for name, n in split:
            for property, value in data[name]:
                total[property] += n * value
        score = prod(max(0,v) for (p,v) in total.items() if p != 'calories')
        if total['calories'] == 500:
            best = max(best, score)
    return submit.part(2, best)

def gen_splits(names, total):
    if len(names) == 1:
        yield [(names[0], total)]
        return

    for c in range(total + 1):
        for split in gen_splits(names[1:], total - c):
            yield [(names[0], c)] + split

if __name__ == "__main__":
    cli()
