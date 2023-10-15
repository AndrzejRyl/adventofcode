from solutions.day7.utils import parse_commands, Crawler
from utils.read_file import read_file

TOTAL_SPACE = 70000000
SPACE_NEEDED_FOR_UPDATE = 30000000


def day7_task2():
    task_input = read_file('inputs/day7.txt')

    commands = parse_commands(task_input)
    crawler = Crawler()
    crawler.crawl(commands)

    total_used_space = crawler.get_total_size(crawler.root)
    unused_space = TOTAL_SPACE - total_used_space
    required_additional_space = SPACE_NEEDED_FOR_UPDATE - unused_space
    total_dir_sizes = {directory: crawler.get_total_size(directory) for directory in crawler.directories}

    for directory, size in sorted(total_dir_sizes.items(), key=lambda x: x[1]):
        if size >= required_additional_space:
            return size
