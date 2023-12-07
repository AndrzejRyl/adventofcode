from collections import defaultdict


def parse_input(task_input):
    result = []

    for line in task_input.split("\n"):
        result.append([int(item) for item in line])

    return result


def get_visible_trees(grid):
    result = set()
    rows_count = len(grid)
    col_count = len(grid[0])

    for row_idx in range(1, rows_count - 1):
        max_height = grid[row_idx][0]
        for col_idx in range(1, col_count - 1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

        max_height = grid[row_idx][-1]
        for col_idx in range(col_count - 2, 0, -1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

    for col_idx in range(1, col_count - 1):
        max_height = grid[0][col_idx]
        for row_idx in range(1, rows_count - 1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

        max_height = grid[-1][col_idx]
        for row_idx in range(rows_count - 2, 0, -1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

    # Add boundaries
    for row_idx in range(0, rows_count):
        result.add("%s_%s" % (row_idx, 0))
        result.add("%s_%s" % (row_idx, col_count - 1))

    for col_idx in range(1, col_count - 1):
        result.add("%s_%s" % (0, col_idx))
        result.add("%s_%s" % (rows_count - 1, col_idx))

    return result


def get_max_scenic_score_tree(grid):
    result = set()
    rows_count = len(grid)
    col_count = len(grid[0])
    scenic_scores = defaultdict(int)

    for row_idx in range(0, rows_count):
        max_height = grid[row_idx][0]
        for col_idx in range(1, col_count):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

        max_height = grid[row_idx][-1]
        for col_idx in range(col_count - 2, 1, -1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

    for col_idx in range(0, col_count):
        max_height = grid[0][col_idx]
        for row_idx in range(1, rows_count):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

        max_height = grid[-1][col_idx]
        for row_idx in range(rows_count - 2, 1, -1):
            if grid[row_idx][col_idx] > max_height:
                max_height = grid[row_idx][col_idx]
                result.add("%s_%s" % (row_idx, col_idx))

    # Add boundaries
    for row_idx in range(0, rows_count):
        result.add("%s_%s" % (row_idx, 0))
        result.add("%s_%s" % (row_idx, col_count - 1))

    for col_idx in range(1, col_count - 1):
        result.add("%s_%s" % (0, col_idx))
        result.add("%s_%s" % (rows_count - 1, col_idx))

    return result
