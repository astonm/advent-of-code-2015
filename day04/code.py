from util import *
import aoc

submit = aoc.for_day(4)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]

    suffix = None
    for line in data:
        suffix = find_suffix(line)
        if len(data) > 1:
            print(suffix)
    return submit.part(1, suffix)

def find_suffix(prefix, difficulty=5):
    import hashlib
    for n in count(1):
        s = prefix + str(n)
        if hashlib.md5(s.encode("utf8")).hexdigest().startswith("0"*difficulty):
            return n

@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]

    suffix = None
    for line in data:
        suffix = find_suffix(line, difficulty=6)
        if len(data) > 1:
            print(suffix)
    return submit.part(2, suffix)


if __name__ == "__main__":
    cli()
