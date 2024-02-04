from util import *
import aoc

submit = aoc.for_day(11)


@click.group()
def cli():
    pass


def process_line(line):
    return line

LETTERS = "abcdefghijklmnopqrstuvwxyz"

@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    data = [process_line(l) for l in read_file(input)]

    for password in data:
        next_valid_password = next_valid(password)
        print(next_valid_password)

    return submit.part(1, next_valid_password)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    data = [process_line(l) for l in read_file(input)]

    for password in data:
        next_valid_password = next_valid(next_valid(password))
        print(next_valid_password)

    return submit.part(2, next_valid_password)


def next_password(password):
    password = list(password)

    i = len(password)
    carry = True
    while carry:
        carry = False

        i -= 1
        if i < 0:
            password = ["a"] + password
            break

        next_ind = LETTERS.index(password[i]) + 1
        if next_ind == 26:
            next_ind = 0
            carry = True

        next_c = LETTERS[next_ind]
        password[i] = next_c

    return "".join(password)

def is_valid(password):
    if any(c in password for c in "iol"):
        return False
    if len(set(x for (x,y) in pairwise(password) if x == y)) < 2:
        return False
    if not any(("".join(run) in LETTERS) for run in windowed(password, 3)):
        return False
    return True

def next_valid(password):
    while True:
        password = next_password(password)
        if is_valid(password):
            return password


if __name__ == "__main__":
    cli()
