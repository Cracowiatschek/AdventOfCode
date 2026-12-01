from collections import Counter

name: str = "Day 1: Dusty Shed"


def count_items(items: list[str]) -> Counter :
    counter: Counter = Counter(items)
    return counter

def multiply_n_most_common(items: Counter, n: int, reverse:bool = False) -> int :
    counter: list[tuple] = items.most_common(n)
    if reverse:
        counter: list[tuple] = items.most_common()[::-1][:3]
    result: int = 1
    for item in counter:
        result *= int(item[0])

    return result


def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body
    solution_1: int = multiply_n_most_common(count_items(data), 3)
    solution_2: int = multiply_n_most_common(count_items(data), 3, reverse=True)

    return solution_1, solution_2  # change variables to correct
                