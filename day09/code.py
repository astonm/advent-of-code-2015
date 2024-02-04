from util import *
import aoc

submit = aoc.for_day(9)


@click.group()
def cli():
    pass


def process_line(line):
    return parse("{} to {} = {:d}", line)

def process_input(input):
    data = [process_line(l) for l in read_file(input)]
    dists = {}
    cities = set()
    for a, b, d in data: # type: ignore
        dists[(a,b)] = dists[(b,a)] = d
        cities.add(a)
        cities.add(b)
    return cities, dists

@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    cities, dists = process_input(input)
    return submit.part(1, min(path_dist(path, dists) for path in permutations(cities)))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    cities, dists = process_input(input)
    return submit.part(2, max(path_dist(path, dists) for path in permutations(cities)))


def path_dist(path, dists):
    return sum(dists[p] for p in pairwise(path))

if __name__ == "__main__":
    cli()
