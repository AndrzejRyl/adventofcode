from solutions.day2.utils import get_tournament_score, get_shape, get_choice_based_on_strategy
from utils.read_file import read_file


def day2_task2():
    task_input = read_file('inputs/day_2.txt')

    score = 0
    for line in task_input.split("\n"):
        (opponent_choice, your_strategy) = line.split()
        your_choice = get_choice_based_on_strategy(opponent_choice, your_strategy)
        score += get_tournament_score(opponent_choice, your_choice)
        score += get_shape(your_choice).score

    return score
