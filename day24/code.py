from util import *
import aoc

submit = aoc.for_day(24)


@click.group()
def cli():
    pass


def process_line(line):
    return int(line)


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = set([process_line(l) for l in read_file(input)])
    res = find_min_sum_subsets(data, sum(data) // 3)
    return submit.part(1, min((len(s), prod(s)) for s in res)[1])


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = set([process_line(l) for l in read_file(input)])
    res = find_min_sum_subsets(data, sum(data) // 4)
    return submit.part(2, min((len(s), prod(s)) for s in res)[1])


def find_min_sum_subsets(elms, target):
    out = []
    for subset in powerset(elms):
        if out and len(subset) > len(out[0]):
            break
        if sum(subset) == target:
            out.append(subset)
    return out


if __name__ == "__main__":
    cli()
