from util import *
import aoc

submit = aoc.for_day(22)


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
    wizard, boss = process_input(input)
    return submit.part(1, min_mana_used(wizard, boss))


@cli.command()
@click.argument("input", type=click.File())
def part2(input):
    wizard, boss = process_input(input)
    return submit.part(2, min_mana_used(wizard, boss, hard_mode=True))


@dataclass(frozen=True)
class Player:
    hp: int
    armor: int = 0
    mana: int = 0
    damage: int = 0

    def add(self, **kw):
        args = {}
        for k in ("hp", "mana", "damage"):
            args[k] = getattr(self, k) + kw.get(k, 0)
        return Player(**args)


@dataclass(frozen=True)
class Effects:
    shield_timer: int = 0
    poison_timer: int = 0
    recharge_timer: int = 0

    def start(self, **kw):
        args = {}
        for k in ("shield_timer", "poison_timer", "recharge_timer"):
            args[k] = kw.get(k, getattr(self, k))
        return Effects(**args)

    def tick(self):
        args = {}
        for k in ("shield_timer", "poison_timer", "recharge_timer"):
            args[k] = max(0, getattr(self, k) - 1)
        return Effects(**args)


def min_mana_used(wizard, boss, hard_mode=False):
    min_mana_used = inf
    q: list[tuple[Player, Player, bool, Effects, int]] = []
    q.append((wizard, boss, False, Effects(), 0))
    while q:
        wizard, boss, boss_turn, effects, mana_used = q.pop(0)

        if hard_mode and not boss_turn:
            wizard = wizard.add(hp=-1)

        if effects.poison_timer:
            boss = boss.add(hp=-3)
        if effects.recharge_timer:
            wizard = wizard.add(mana=101)
        wizard_armor = wizard.armor + (7 if effects.shield_timer else 0)
        effects = effects.tick()

        if wizard.hp <= 0:
            continue
        if boss.hp <= 0:
            min_mana_used = min(min_mana_used, mana_used)
            continue
        if mana_used > min_mana_used:
            continue

        next_turn = not boss_turn
        if boss_turn:
            wizard_damage = max(1, boss.damage - wizard_armor)
            q.append(
                (
                    wizard.add(hp=-wizard_damage),
                    boss,
                    next_turn,
                    effects,
                    mana_used,
                )
            )
        else:
            if wizard.mana >= 53:
                q.append(
                    (
                        wizard.add(mana=-53),
                        boss.add(hp=-4),
                        next_turn,
                        effects,
                        mana_used + 53,
                    )
                )

            if wizard.mana >= 73:
                q.append(
                    (
                        wizard.add(mana=-73, hp=+2),
                        boss.add(hp=-2),
                        next_turn,
                        effects,
                        mana_used + 73,
                    )
                )

            if not effects.shield_timer:
                if wizard.mana >= 113:
                    q.append(
                        (
                            wizard.add(mana=-113),
                            boss,
                            next_turn,
                            effects.start(shield_timer=6),
                            mana_used + 113,
                        )
                    )

            if not effects.poison_timer:
                if wizard.mana >= 173:
                    q.append(
                        (
                            wizard.add(mana=-173),
                            boss,
                            next_turn,
                            effects.start(poison_timer=6),
                            mana_used + 173,
                        )
                    )

            if not effects.recharge_timer:
                if wizard.mana >= 229:
                    q.append(
                        (
                            wizard.add(mana=-229),
                            boss,
                            next_turn,
                            effects.start(recharge_timer=5),
                            mana_used + 229,
                        )
                    )
    return min_mana_used


if __name__ == "__main__":
    cli()
