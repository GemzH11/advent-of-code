from pathlib import Path

# Always called from the day script which is in another subfolder
INPUTS_LOC = Path("../../../inputs")

def load_input_line(filename: str, year: int = 2015, strip_empty: bool = True) -> str:
    """
    Load the first line of the input file for Advent of Code challenges.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - strip_empty (bool): If True, removes empty lines
    - year (int): The year to load data for

    Returns:
    - str: the first input line
    """
    file_path = INPUTS_LOC / str(year) / filename

    # Read the file
    with file_path.open() as f:
        line = f.readline().strip()

    return line


def load_input_line_int(filename: str, year: int = 2015, strip_empty: bool = True) -> int:
    """
    Load the first line of the input file for Advent of Code challenges and convet it to an integer.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - strip_empty (bool): If True, removes empty lines
    - year (int): The year to load data for

    Returns:
    - int: the first input line as an integer
    """
    line = load_input_line(filename, year, strip_empty)
    return int(line)


def load_input_list(filename: str, year: int = 2015, strip_empty: bool = True) -> list[str]:
    """
    Load the input file for Advent of Code challenges.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - strip_empty (bool): If True, removes empty lines
    - year (int): The year to load data for

    Returns:
    - list[str]: A list of input lines as strings
    """
    file_path = INPUTS_LOC / str(year) / filename

    # Read the file
    with file_path.open() as f:
        lines = f.read().splitlines()

    # Optional: remove empty lines
    if strip_empty:
        return [line for line in lines if line.strip() != ""]

    return lines


def load_input_list_int(filename: str, year: int = 2015, strip_empty: bool = True) -> list[int]:
    """
    Load the input file for Advent of Code challenges and convert lines to integers.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - strip_empty (bool): If True, removes empty lines
    - year (int): The year to load data for

    Returns:
    - list[int]: A list of input lines as integers
    """
    lines = load_input_list(filename, year, strip_empty)
    return [int(line) for line in lines]


def load_groups(filename: str, year=2015) -> list[list[str]]:
    """
    Load the input file and split it into groups separated by empty lines.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - year (int): The year to load data for

    Returns:
    - list[list[str]]: A list of groups, where each group is a list of strings
    """
    file_path = INPUTS_LOC / str(year) / filename

    with file_path.open() as f:
        raw_groups = f.read().strip().split("\n\n")

    return [group.splitlines() for group in raw_groups]


def load_groups_int(filename: str, year: int = 2015) -> list[list[int]]:
    """
    Load the input file and split it into groups separated by empty lines,
    converting each line to an integer.

    Parameters:
    - filename (str): The filename relative to the 'inputs/' folder
    - year (int): The year to load data for

    Returns:
    - list[list[int]]: A list of groups, where each group is a list of integers
    """
    string_groups = load_groups(filename, year)
    return [[int(line) for line in group] for group in string_groups]
