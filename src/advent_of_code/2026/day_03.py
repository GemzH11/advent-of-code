from itertools import combinations

from advent_of_code import helpers


def forms_square(input: list[str], row: int, col: int, sq_size: int) -> bool:
    return input[row][col + sq_size] == "#" and input[row + sq_size][col] == "#" and input[row + sq_size][
        col + sq_size] == "#"


def part_1(input: list[str]) -> None:
    # Part 1: how many tree-squares does the map contain (row/col lines)?
    total_squares = 0
    for i, row in enumerate(input):
        for j, cell in enumerate(row):
            if cell == "#":
                # i.e. we have found a tree
                # Get how many sized squares we want to check
                max_sq_size = min(len(input[i]) - j, len(input) - i)
                for k in range(1, max_sq_size):
                    if forms_square(input, i, j, k):
                        total_squares += 1

    print("Part 1 answer:", total_squares)


def get_all_trees(input: list[str]) -> set:
    trees = set()
    for i, row in enumerate(input):
        for j, cell in enumerate(row):
            if cell == "#":
                trees.add((i, j))

    return trees


def is_valid_coordinate(input: list[str], coord: tuple[int, int]) -> bool:
    return 0 <= coord[0] < len(input) and 0 <= coord[1] < len(input[0])


def forms_rotated_square(input: list[str], corner_c: tuple[int, int], corner_d: tuple[int, int]):
    return is_valid_coordinate(input, corner_c) and is_valid_coordinate(input, corner_d) and input[corner_c[0]][
        corner_c[1]] == "#" and input[corner_d[0]][corner_d[1]] == "#"


def part_2(input: list[str]):
    # Part 1: how many tree-squares does the map contain (rotated)?
    squares = set()

    for pair in combinations(get_all_trees(input), 2):
        row_vec = pair[1][0] - pair[0][0]
        col_vec = pair[1][1] - pair[0][1]
        vec = [-col_vec, row_vec]

        corner_c = (pair[0][0] + vec[0], pair[0][1] + vec[1])
        corner_d = (pair[1][0] + vec[0], pair[1][1] + vec[1])

        square = frozenset([pair[0], pair[1], corner_c, corner_d])
        if square not in squares and forms_rotated_square(input, corner_c, corner_d):
            squares.add(square)

    print("Part 2 answer:", len(squares))


input = helpers.load_input_list("day03.txt", 2026)
part_1(input)
part_2(input)
