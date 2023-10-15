from solutions.day7.utils import parse_commands, Crawler
from utils.read_file import read_file

MAX_DIRECTORY_SIZE = 100000


def day7_task1():
    task_input = read_file('inputs/day7.txt')

    commands = parse_commands(task_input)
    crawler = Crawler()
    crawler.crawl(commands)

    result = 0

    for directory in crawler.directories:
        total_size = crawler.get_total_size(directory)
        if total_size <= MAX_DIRECTORY_SIZE:
            result += total_size

    return result
