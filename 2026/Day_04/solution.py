
name: str = "Day 4: Perilous Pier"


def find_minimal_period(sequence: str) -> int:
    n = len(sequence)

    for period in range(1, n + 1):
        pattern = ['?'] * period
        valid = True

        for i, char in enumerate(sequence):
            if char == '?':
                continue

            j = i % period

            if pattern[j] == '?':
                pattern[j] = char
            elif pattern[j] != char:
                valid = False
                break

        if valid:
            return period

    return n

def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body
    solution_1: int = sum([find_minimal_period(i) for i in data])
    solution_2: int = find_minimal_period("".join(data))

    return solution_1, solution_2  # change variables to correct
                