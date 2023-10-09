from solutions.day6.utils import find_distinct_packet
from utils.read_file import read_file


def day6_task1():
    task_input = read_file('inputs/day6.txt')

    return find_distinct_packet(task_input, 4)
