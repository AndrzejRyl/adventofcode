import re
import uuid
from collections import defaultdict


class Command(object):

    def __init__(self, command, result):
        self.command = command
        self.result = result


class Dir(object):

    def __init__(self, name, parent):
        self.id = uuid.uuid4().__str__()
        self.name = name
        self.children = set()
        self.parent = parent

    def add_child(self, directory):
        self.children.add(directory)

    def __repr__(self):
        return "%s: Parent %s" % (self.name, self.parent.name)

    def __hash__(self):
        return hash(self.id)

    def print_recursively(self, level=0):
        print("\t" * level + self.name)
        for child in self.children:
            child.print_recursively(level + 1)


CD_DIRECTORY_PATTERN = re.compile(r"\$ cd (.*)")
LS_DIRECTORY_FILES_PATTERN = re.compile(r"(\d+) .*\n")
LS_DIRECTORY_DIRECTORIES_PATTERN = re.compile(r"dir (.*)\n")


class Crawler(object):

    def __init__(self):
        self.root = Dir("/", 0)
        self.current_dir = None
        self.breadcrumbs = []
        self.dir_sizes = defaultdict(int)
        self.directories = {self.root}
        self.current_level = -1

    def __change_dir(self, dir_name):
        if dir_name == "..":
            self.breadcrumbs.pop()
            self.current_dir = self.breadcrumbs[-1]
            self.current_level -= 1
        elif dir_name == "/":
            self.current_level = 0
            self.current_dir = self.root
            self.breadcrumbs = [self.root]
        else:
            self.current_level += 1
            directory = self.__get_directory(dir_name, self.current_dir)
            self.current_dir = directory
            self.breadcrumbs.append(directory)

    def crawl(self, commands):
        for command in commands:
            if command.command.startswith("$ cd"):
                for match in CD_DIRECTORY_PATTERN.finditer(command.command):
                    self.__change_dir(match.group(1))
            elif command.command.startswith("$ ls"):
                for match in LS_DIRECTORY_FILES_PATTERN.finditer(command.result):
                    self.dir_sizes[self.current_dir.id] += int(match.group(1))
                for match in LS_DIRECTORY_DIRECTORIES_PATTERN.finditer(command.result):
                    self.current_dir.add_child(self.__get_directory(match.group(1), self.current_dir))
            else:
                raise Exception("Unknown command!")

    def __get_directory(self, directory_name, parent):
        for directory in self.directories:
            if directory.name == directory_name and directory.parent.id == parent.id:
                return directory

        new_directory = Dir(directory_name, parent)
        self.directories.add(new_directory)
        return new_directory

    def __get_directory_base_size(self, searched_dir):
        for directory in self.directories:
            if directory.id == searched_dir.id:
                return self.dir_sizes[directory.id]

    def get_total_size(self, directory):
        result = self.__get_directory_base_size(directory)

        for child in directory.children:
            result += self.get_total_size(child)

        return result


def parse_commands(task_input):
    current_command = ""
    current_result = ""

    commands = []
    for line in task_input.split("\n"):
        if line.startswith("$"):
            if current_command != "":
                commands.append(Command(current_command, current_result))
            current_command = line
            current_result = ""
        else:
            current_result += (line + "\n")

    if current_result != "":
        commands.append(Command(current_command, current_result))

    return commands
