from util import *
import aoc

submit = aoc.for_day(23)


@click.group()
def cli():
    pass


def process_line(line) -> tuple[str, str, Optional[int]]:
    m = re.match(r"([a-z]+) ([a-z])?[\s,]*([+\-\d]+)?", line)
    assert m

    inst = list(m.groups())
    return (inst[0], inst[1], softint(inst[2]))


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]
    reg = run_program(data)
    return submit.part(1, reg["b"])


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]
    reg = run_program(data, {"a": 1})
    return submit.part(2, reg["b"])


def run_program(insts, init={}):
    reg: dict[str, int] = defaultdict(int)
    for k, v in init.items():
        reg[k] = v

    ip = 0
    while 0 <= ip < len(insts):
        op, r, offset = insts[ip]
        if op == "hlf":
            reg[r] = reg[r] // 2
        if op == "tpl":
            reg[r] = reg[r] * 3
        if op == "inc":
            reg[r] = reg[r] + 1

        if (
            (op == "jmp")
            or (op == "jie" and reg[r] % 2 == 0)
            or (op == "jio" and reg[r] == 1)
        ):
            assert offset
            ip += offset
        else:
            ip += 1

    return reg


if __name__ == "__main__":
    cli()
