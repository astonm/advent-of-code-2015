from util import *
import aoc

submit = aoc.for_day(19)


@click.group()
def cli():
    pass


def process_input(input):
    rule_part, start = input.read().rstrip().split("\n\n")
    rules = [tuple(rule.split(" => ")) for rule in rule_part.split("\n")]
    return start, rules


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    start, rules = process_input(input)
    return submit.part(1, len(run_step(start, rules)))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    target, rules = process_input(input)
    reverse_rules = [(y, x) for (x, y) in rules]
    base = "e"

    seen = set()
    q = PriorityQueue()
    q.put((len(target), 0, target))

    while not q.empty():
        _, steps, curr = q.get()

        if curr == base:
            return submit.part(2, steps)

        for r in run_step(curr, reverse_rules):
            if r not in seen:
                seen.add(r)
                q.put((len(r), steps + 1, r))


def run_step(molecule, rules):
    out: set[tuple] = set()
    for search, replace in rules:
        l = len(search)
        for i in range(len(molecule)):
            if molecule[i : i + l] == search:
                before, after = molecule[:i], molecule[i + l :]
                replaced = before + replace + after
                out.add(replaced)
    return out


if __name__ == "__main__":
    cli()
