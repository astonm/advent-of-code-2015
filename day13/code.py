from util import *
import aoc

submit = aoc.for_day(13)


@click.group()
def cli():
    pass


def process_line(line):
    tmpl = "{} would {} {:d} happiness units by sitting next to {}."
    x, dir, amt, y = parse(tmpl, line)
    return (x,y), amt * (1 if dir == "gain" else -1)


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = dict(process_line(l) for l in read_file(input))
    people = set(x for (x,y) in data)
    return submit.part(1, max(table_sum(p, data) for p in permutations(people)))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = dict(process_line(l) for l in read_file(input))
    people = set(x for (x,y) in data)
    people.add("myself")
    return submit.part(2, max(table_sum(p, data) for p in permutations(people)))


def table_sum(order, scores):
    def score(pair):
        rev = pair[1], pair[0]
        return scores.get(pair,0) + scores.get(rev, 0)

    order = list(order) + [order[0]] # handle cycle
    return sum(score(p) for p in pairwise(order))

if __name__ == "__main__":
    cli()
