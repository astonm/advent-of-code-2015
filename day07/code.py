from util import *
import aoc
import keyword

submit = aoc.for_day(7)


@click.group()
def cli():
    pass


def process_line(line):
    expr, var = line.split(" -> ")

    subs = {
        "RSHIFT": ">>",
        "LSHIFT": "<<",
        "NOT": "65535 -",
        "AND": "&",
        "OR": "|",
    }

    # also sub keywords ('if') and builtins ('id')
    for kw in list(keyword.kwlist) + dir(__builtins__):
        subs[kw] = kw + "_"

    for find, replace in subs.items():
        var = var.replace(find, replace)
        expr = expr.replace(find, replace)
    return var, expr


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    wires = dict([process_line(l) for l in read_file(input)])
    return submit.part(1, wire_value("a", wires))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    wires = dict([process_line(l) for l in read_file(input)])
    return submit.part(2, wire_value("a", wires, {"b": 46065}))


def wire_value(name, wires, cache={}):
    while name not in cache:
        try:
            cache[name] = eval(wires[name], {}, cache)
        except NameError as e:
            cache[e.name] = wire_value(e.name, wires, cache)

    return cache[name]

if __name__ == "__main__":
    cli()
