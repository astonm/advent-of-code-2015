from util import *
import aoc

submit = aoc.for_day(21)


@click.group()
def cli():
    pass


def process_input(input):
    descs = input.read().strip().lower()
    descs = descs.replace("hit points", "hp").replace(" ", "")
    out = []
    for d in descs.split("\n\n"):
        attrs = {}
        for line in d.split("\n"):
            k, v = line.split(":")
            attrs[k] = int(v)
        out.append(Player(**attrs))
    return out


@cli.command()
@click.argument("input", type=click.File())
def part1(input):
    base_player, base_boss = process_input(input)

    if "ex" in input.name:
        item_options = [()]
    else:
        item_options = get_item_options()

    min_cost = inf
    for items in item_options:
        player = base_player.copy()
        boss = base_boss.copy()

        cost = equip_items(player, items)
        if get_winner([player, boss]) == 0:
            min_cost = min(min_cost, cost)

    return submit.part(1, min_cost)


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    base_player, base_boss = process_input(input)

    if "ex" in input.name:
        item_options = [()]
    else:
        item_options = get_item_options()

    max_cost = 0
    for items in item_options:
        player = base_player.copy()
        boss = base_boss.copy()

        cost = equip_items(player, items)
        if get_winner([player, boss]) != 0:
            max_cost = max(max_cost, cost)

    return submit.part(2, max_cost)


@dataclass
class Player:
    hp: int
    damage: int
    armor: int

    def copy(self):
        return Player(self.hp, self.damage, self.armor)


@dataclass
class Item:
    name: str
    cost: int
    damage: int
    armor: int


NotEquipped = Item("<not equipped>", 0, 0, 0)

WEAPONS = [
    Item("Dagger", 8, 4, 0),
    Item("Shortsword", 10, 5, 0),
    Item("Warhammer", 25, 6, 0),
    Item("Longsword", 40, 7, 0),
    Item("Greataxe", 74, 8, 0),
]

ARMOR = [
    Item("Leather", 13, 0, 1),
    Item("Chainmail", 31, 0, 2),
    Item("Splintmail", 53, 0, 3),
    Item("Bandedmail", 75, 0, 4),
    Item("Platemail", 102, 0, 5),
]

RINGS = [
    Item("Damage +1", 25, 1, 0),
    Item("Damage +2", 50, 2, 0),
    Item("Damage +3", 100, 3, 0),
    Item("Defense +1", 20, 0, 1),
    Item("Defense +2", 40, 0, 2),
    Item("Defense +3", 80, 0, 3),
]


def get_item_options():
    item_options = product(
        WEAPONS, ARMOR + [NotEquipped], [p for p in powerset(RINGS) if len(p) <= 2]
    )
    for items in item_options:
        # last element is a nested permutation
        yield items[:-1] + items[-1]


def equip_items(player, items):
    cost = 0
    for item in items:
        player.armor += item.armor
        player.damage += item.damage
        cost += item.cost
    return cost


def get_winner(players):
    for a, b in cycle([(0, 1), (1, 0)]):
        net_damage = max(1, players[a].damage - players[b].armor)
        players[b].hp -= net_damage
        if players[b].hp <= 0:
            return a


if __name__ == "__main__":
    cli()
