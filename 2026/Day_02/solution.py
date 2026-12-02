name: str = "Day 2: Fulminating Farmland"

INSTRUCTIONS: tuple = ('r','o','y','g','b','v')

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            current = self.head

            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    def solve_last_item(self):
        current = self.head
        first_item = self.head
        while True:
            current = current.next
            if current.next is None:
                current.next = first_item
                break


def build_linked_list(data) -> LinkedList:
    linked_list = LinkedList()
    for i in data:
        linked_list.append(i)

    linked_list.solve_last_item()
    return linked_list

def distance(start: str, end: str) -> int:
    start_index = INSTRUCTIONS.index(start)
    end_index = INSTRUCTIONS.index(end)

    return (end_index - start_index) % len(INSTRUCTIONS)


def run_program(program: str) -> int:
    result: int = 0
    robot = build_linked_list(INSTRUCTIONS)

    current = robot.head
    instructions: list[str] = list(program)

    while True:
        current = current.next
        if len(instructions) == 0:
            break

        result += 1
        if instructions[0] == current.data:
            instructions.pop(0)
    return result


def run_fixed_program(program: str) -> int:
    result: int = 0
    instructions: list[str] = list(program)

    result += len(instructions) * len(INSTRUCTIONS)
    result -= max([INSTRUCTIONS.index(i) for i in set(instructions)])
    return result


def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body
    solution_1: int = run_program(data[0])
    solution_2: int = run_fixed_program(data[0])

    return solution_1, solution_2  # change variables to correct
                