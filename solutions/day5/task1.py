import re

from solutions.day5.utils import parse_input, get_cargo_tops
from utils.read_file import read_file


def day5_task1():
    task_input = read_file('inputs/day5.txt')

    cargo, moves = parse_input(task_input)

    for move in moves:
        for _ in range(0, move.amount):
            item = cargo[move.from_idx].pop()
            cargo[move.to_idx].append(item)

    return get_cargo_tops(cargo)
