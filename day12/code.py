from util import *
import aoc

submit = aoc.for_day(12)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    for line in data:
        j = json.loads(line)
        print(int_sum(j))
    return submit.part(1, int_sum(j))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    for line in data:
        j = json.loads(line)
        print(int_sum(j, "red"))
    return submit.part(2, int_sum(j, "red"))

def int_sum(tree, ignore_if_val=None):
    if type(tree) is list:
        return sum(int_sum(x, ignore_if_val) for x in tree)
    elif type(tree) is dict:
        vals = list(tree.values())
        if ignore_if_val in vals:
            return 0
        else:
            return sum(int_sum(x, ignore_if_val) for x in vals)
    elif type(tree) is int:
        return tree
    else:
        return 0


if __name__ == "__main__":
    cli()
