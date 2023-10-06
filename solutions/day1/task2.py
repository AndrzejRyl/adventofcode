from utils.read_file import read_file


def update_max_calories(max_calories, current_calories):
    if current_calories > max_calories[0] or max_calories[0] == 0:
        max_calories[0] = current_calories
    elif current_calories > max_calories[1] or max_calories[1] == 0:
        max_calories[1] = current_calories
    elif current_calories > max_calories[2] or max_calories[2] == 0:
        max_calories[2] = current_calories


def day1_task2():
    task_input = read_file('inputs/day_1.txt')

    max_calories = [0, 0, 0]
    current_calories = 0
    for line in task_input.split('\n'):
        if line == '':
            update_max_calories(max_calories, current_calories)
            current_calories = 0
        else:
            current_calories += int(line)

    update_max_calories(max_calories, current_calories)
    return sum(max_calories)
