from util import *
import aoc

submit = aoc.for_day(25)


@click.group()
def cli():
    pass


def process_line(line):
    return ints(line)


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    row, col = [process_line(l) for l in read_file(input)][0]
    ind = get_index(row, col)
    codes = generate_codes()
    return submit.part(1, nth(codes, ind))


def get_index(row, col):
    ind = 0
    for i in range(col + 1):
        ind += i
    for i in range(row - 1):
        ind += i + col
    return ind - 1  # zero-indexed


def generate_codes():
    code = 20151125
    while True:
        yield code
        code = (code * 252533) % 33554393


if __name__ == "__main__":
    cli()
