class Shape(object):

    def __init__(self, opponent_choice, your_choice, score):
        self.opponent_choice = opponent_choice
        self.your_choice = your_choice
        self.score = score

    def tournament(self, other):
        if self == other:
            return DRAW
        elif (self == ROCK and other == SCISSORS) \
                or (self == SCISSORS and other == PAPER) \
                or (self == PAPER and other == ROCK):
            return WIN
        else:
            return LOSE


class Rock(Shape):

    def __init__(self):
        super().__init__(
            opponent_choice="A",
            your_choice="X",
            score=1
        )


class Paper(Shape):

    def __init__(self):
        super().__init__(
            opponent_choice="B",
            your_choice="Y",
            score=2
        )


class Scissors(Shape):

    def __init__(self):
        super().__init__(
            opponent_choice="C",
            your_choice="Z",
            score=3
        )


WIN_STRATEGY = "Z"
DRAW_STRATEGY = "Y"
LOOSE_STRATEGY = "X"

WIN = 6
DRAW = 3
LOSE = 0

ROCK = Rock()
PAPER = Paper()
SCISSORS = Scissors()


def get_tournament_score(opponent_choice, your_choice):
    opponent_shape = get_shape(opponent_choice)
    your_shape = get_shape(your_choice)

    return your_shape.tournament(opponent_shape)


def get_shape(choice):
    if choice == ROCK.opponent_choice or choice == ROCK.your_choice:
        return ROCK
    elif choice == PAPER.opponent_choice or choice == PAPER.your_choice:
        return PAPER
    elif choice == SCISSORS.opponent_choice or choice == SCISSORS.your_choice:
        return SCISSORS
    else:
        raise Exception("Illegal shape!")


def get_strategy_score(strategy):
    if strategy == WIN_STRATEGY:
        return WIN
    elif strategy == LOOSE_STRATEGY:
        return LOSE
    elif strategy == DRAW_STRATEGY:
        return DRAW
    else:
        raise Exception("Illegal strategy!")


def get_choice_based_on_strategy(opponent_choice, strategy):
    opponent_shape = get_shape(opponent_choice)
    strategy_score = get_strategy_score(strategy)

    if ROCK.tournament(opponent_shape) == strategy_score:
        return ROCK.your_choice
    elif PAPER.tournament(opponent_shape) == strategy_score:
        return PAPER.your_choice
    elif SCISSORS.tournament(opponent_shape) == strategy_score:
        return SCISSORS.your_choice
