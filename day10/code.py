from util import *
import aoc

submit = aoc.for_day(10)


@click.group()
def cli():
    pass


def process_line(line):
    return line


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    val = ""
    for seed in data:
        val = seed
        for _ in range(40):
            val = look_and_say(val)
    return submit.part(1, len(val))

@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    val = ""
    for seed in data:
        val = seed
        for _ in range(50):
            val = look_and_say(val)
    return submit.part(2, len(val))

def look_and_say(s):
    out = ""
    for _, run in groupby(s):
        run = list(run)
        out += f"{len(run)}{run[0]}"
    return out

if __name__ == "__main__":
    cli()
