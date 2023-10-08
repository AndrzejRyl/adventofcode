from solutions.day4.utils import decode_input
from utils.read_file import read_file


def day4_task1():
    task_input = read_file('inputs/day4.txt')

    result = 0
    for line in task_input.split("\n"):
        elf1_start, elf1_end, elf2_start, elf2_end = decode_input(line)

        if (elf1_start <= elf2_start <= elf1_end and elf1_start <= elf2_end <= elf1_end) \
                or (elf2_start <= elf1_start <= elf2_end and elf2_start <= elf1_end <= elf2_end):
            result += 1

    return result
