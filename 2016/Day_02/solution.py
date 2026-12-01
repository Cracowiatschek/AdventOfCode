
name: str = "Day 2: Bathroom Security"

class Keyboard:
    def __init__(self):
        self.KEYBOARD: list = [
            ['1', '2', '3'],
            ['4', '5' ,'6'],
            ['7', '8', '9']
        ]
        self.MIN_POSITION: tuple[int, int] = (0,0)
        self.MAX_POSITION: tuple[int, int] = (2,2)
        self.DIRECTION_MAP: dict[str, tuple[int,int]] = dict(
            U=(0,-1),
            D=(0,1),
            L=(-1,0),
            R=(1,0),
        )
        self.CODE: str = ""

        self.instructions: list[str] = []
        self.position: tuple[int, int] = (1,1)

    def read_data(self, data: list[str]):
        self.instructions = data

    def move(self, instruction: str):
        column: int = self.position[1] + self.DIRECTION_MAP[instruction][0]
        row: int = self.position[0] + self.DIRECTION_MAP[instruction][1]

        if column > self.MAX_POSITION[1]:
            column = self.MAX_POSITION[1]
        if column < self.MIN_POSITION[1]:
            column = self.MIN_POSITION[1]
        if row > self.MAX_POSITION[0]:
            row = self.MAX_POSITION[0]
        if row < self.MIN_POSITION[0]:
            row = self.MIN_POSITION[0]

        if self.KEYBOARD[row][column] != ' ':
            self.position = (row, column)

    def read(self):
        self.CODE += self.KEYBOARD[self.position[0]][self.position[1]]

    def setup_new_keyboard(self, keyboard: list[list[str]]):
        self.KEYBOARD: list = keyboard

    def reset(self, max_position: tuple[int, int]|None):
        for i, row in enumerate(self.KEYBOARD):
            for j, column in enumerate(row):
                if column == '5':
                    self.position = (i, j)
                    self.CODE = ""
                    break
        if max_position is not None:
            self.MAX_POSITION = max_position

    def execute(self):
        for line in self.instructions:
            instructions: list[str] = list(line)
            for instruction in instructions:
                self.move(instruction)

            self.read()

        return self.CODE



def output(data: list[str]) -> tuple:  # get solution outputs for framework
    k = Keyboard()

    k.read_data(data)
    k.reset(None)
    k.execute()
    solution_1: str = k.CODE
    k.setup_new_keyboard([
        [' ', ' ', '1', ' ', ' '],
        [' ', '2', '3', '4', ' '],
        ['5', '6', '7', '8', '9'],
        [' ', 'A', 'B', 'C', ' '],
        [' ', ' ', 'D', ' ', ' ']
    ])
    k.reset((4, 4))
    k.execute()

    solution_2: str = k.CODE

    return solution_1, solution_2  # change variables to correct
                