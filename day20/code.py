from util import *
import aoc

submit = aoc.for_day(20)


@click.group()
def cli():
    pass


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    min_presents = int(input.read())
    for n in count(1):
        s = sum_of_divisors(n)
        if s * 10 > min_presents:
            return submit.part(1, n)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    min_presents = int(input.read())
    s = Counter()
    for n, s in gen_divisor_sum_50x():
        if s * 11 > min_presents:
            return submit.part(2, n)


def sum_of_divisors(n):
    prime_factors = groupby(factor(n))
    grouped = [(f, len(list(r))) for f, r in prime_factors]
    out = 1
    for f, p in grouped:
        # see https://mathschallenge.net/library/number/sum_of_divisors
        s = (f ** (p + 1) - 1) // (f - 1)
        out *= s
    return out


def gen_divisor_sum_50x():
    c = Counter()
    for n in count(1):
        for k in range(1, 51):
            c[n * k] += n
        yield n, c[n]


if __name__ == "__main__":
    cli()
