from solutions.day8.utils import parse_input, get_visible_trees
from utils.read_file import read_file


def day8_task1():
    task_input = read_file('inputs/day8.txt')

    grid = parse_input(task_input)
    visible_trees = get_visible_trees(grid)

    return len(visible_trees)

