from solutions.day3.utils import get_priority
from utils.read_file import read_file


def day3_task1():
    task_input = read_file('inputs/day3.txt')

    result = 0
    for rucksack in task_input.split("\n"):
        first_compartment = rucksack[:len(rucksack) // 2]
        second_compartment = rucksack[len(rucksack) // 2:]

        priorities = set()
        for letter in first_compartment:
            priorities.add(get_priority(letter))

        for letter in second_compartment:
            priority = get_priority(letter)
            if priority in priorities:
                result += priority
                break

    return result
