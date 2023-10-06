from solutions.day2.utils import get_tournament_score, get_shape
from utils.read_file import read_file


def day2_task1():
    task_input = read_file('inputs/day_2.txt')

    score = 0
    for line in task_input.split("\n"):
        (opponent_choice, your_choice) = line.split()
        score += get_tournament_score(opponent_choice, your_choice)
        score += get_shape(your_choice).score

    return score
