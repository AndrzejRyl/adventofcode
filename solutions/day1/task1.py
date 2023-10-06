from utils.read_file import read_file


def day1_task1():
    task_input = read_file('inputs/day_1.txt')

    max_calories = 0
    current_calories = 0
    for line in task_input.split('\n'):
        if line == '':
            max_calories = max(max_calories, current_calories)
            current_calories = 0
        else:
            current_calories += int(line)

    max_calories = max(max_calories, current_calories)
    return max_calories
