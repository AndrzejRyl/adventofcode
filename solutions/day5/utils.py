import re


class Move(object):

    def __init__(self, from_idx, to_idx, amount):
        self.from_idx = from_idx
        self.to_idx = to_idx
        self.amount = amount


def parse_cargo_input(input):
    cargo_numbers = input.split("\n")[-1]
    ships_size = int(cargo_numbers.split(" ")[-1])

    cargo = [[] for _ in range(0, ships_size)]

    for line in input.split("\n")[:-1]:
        for idx in range(0, ships_size):
            cargo_item = line[idx * 4:idx * 4 + 3]
            if cargo_item.strip() != "":
                cargo[idx].append(cargo_item)

    for cargo_ship in cargo:
        cargo_ship.reverse()

    return cargo


def parse_moves_input(moves):
    pattern = re.compile(r"move (\d+) from (\d+) to (\d+)")

    return [
        Move(
            from_idx=int(match.group(2)) - 1,
            to_idx=int(match.group(3)) - 1,
            amount=int(match.group(1))
        ) for match in pattern.finditer(moves)
    ]


def parse_input(input):
    cargo, moves = input.split("\n\n")

    return parse_cargo_input(cargo), parse_moves_input(moves)


def get_cargo_tops(cargo):
    return "".join([re.sub(r"\[|\]", "", ship[-1]) for ship in cargo])
