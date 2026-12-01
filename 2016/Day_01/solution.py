
name: str = "Day 1: No Time for a Taxicab"

turn_map = dict(
    R="right",
    L="left",
)

direction_map = dict(
    right=dict(
        north='east',
        east='south',
        south='west',
        west='north',
    ),
    left=dict(
        north='west',
        west='south',
        south='east',
        east='north',
    )
)

cache: list[list] = [[0,0]]

def output(data: list[str]) -> tuple:  # get solution outputs for framework
    data: list = data[0].split(", ")
    direction: str = 'north'
    position: list = [0, 0]
    first_twice: bool = True
    first_twice_visit_position: list = [0, 0]

    for item in data:
        turn = turn_map[item[0]]
        direction = direction_map[turn][direction]
        streets = int(item[1:])
        for i in range(streets):
            last = position.copy()
            cache.append(last)

            if direction == 'north':
                position[0] += 1
            if direction == 'south':
                position[0] -= 1
            if direction == 'east':
                position[1] += 1
            if direction == 'west':
                position[1] -= 1

            if first_twice and position in cache:

                first_twice_visit_position = [position[0], position[1]]
                first_twice = False

    solution_1: int = abs(position[0]) + abs(position[1])
    solution_2: int = abs(first_twice_visit_position[0]) + abs(first_twice_visit_position[1])

    return solution_1, solution_2  # change variables to correct
