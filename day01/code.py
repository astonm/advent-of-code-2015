from util import *
import aoc

submit = aoc.for_day(1)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]

    floor = None
    for line in data:
        floor = line.count("(") - line.count(")")
        if len(data) > 1:
            print(floor)
    return submit.part(1, floor)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]

    basement_step = -1
    for line in data:
        floor = 0
        for i, c in enumerate(line):
            if c == '(':
                floor += 1
            if c == ')':
                floor -= 1

            if floor < 0:
                basement_step = i + 1
                break

        if len(data) > 1:
            print(basement_step)
    return submit.part(2, basement_step)


if __name__ == "__main__":
    cli()
