from util import *
import aoc

submit = aoc.for_day(5)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    return submit.part(1, sum(1 for line in data if is_nice(line)))

def is_nice(s):
    n_vowels = len([c for c in s if c in "aeiou"])
    if n_vowels < 3:
        return False

    for x,y in zip(s, s[1:]):
        if x == y:
            break
    else:
        return False

    if any(x in s for x in "ab cd pq xy".split()):
        return False

    return True


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    return submit.part(2, sum(1 for line in data if is_nice2(line)))

def is_nice2(s):
    m1 = re.search(r"(..).*\1", s)
    m2 = re.search(r"(.).\1", s)
    return m1 and m2

if __name__ == "__main__":
    cli()
