from util import *
import aoc

submit = aoc.for_day(14)


@click.group()
def cli():
    pass


def process_line(line):
    tmpl = "{} can fly {:d} km/s for {:d} seconds, but then must rest for {:d} seconds."
    return parse(tmpl, line)


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    race_time = 1000 if 'ex' in input.name else 2503

    dists = []
    for name, speed, on_time, off_time in data: # type: ignore
        full_cycles, partial_time = divmod(race_time, on_time + off_time)
        full_dist = on_time * speed
        partial_dist = min(on_time, partial_time) * speed
        dists.append(full_dist * full_cycles + partial_dist)

    return submit.part(1, max(dists))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    race_time = 1000 if 'ex' in input.name else 2503

    def path(name, speed, on_time, off_time):
        d = 0
        for t in count():
            t = t % (on_time + off_time)
            if t < on_time:
                d += speed
            yield d, name

    scores = Counter()
    paths = [path(*args) for args in data]
    for t, positions in enumerate(zip(*paths), 1):
        if t > race_time:
            break
        positions = sorted(positions, reverse=True)
        scores[positions[0][1]] += 1

    pprint(scores)
    return submit.part(2, max(scores.values()))


if __name__ == "__main__":
    cli()
