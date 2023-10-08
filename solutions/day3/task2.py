from solutions.day3.utils import chunks, get_priority
from utils.read_file import read_file


def day3_task2():
    task_input = read_file('inputs/day3.txt')

    result = 0
    for (elf1, elf2, elf3) in chunks(task_input.split("\n"), 3):
        common_letter = [letter for letter in elf1 if letter in elf2 and letter in elf3][0]
        result += get_priority(common_letter)

    return result