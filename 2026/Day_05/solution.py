from collections import deque

name: str = "Day 5: Rhythmic Factory"

f = open("sample.in", "r").read().split('\n')
data = f[0].split(' ')


class RhythmicFactory:
    def __init__(self):
        self.instructions: set = set()
        self.graph: dict = {}
        self.result: set = set()
        self.result2: int = 0

    def read_instructions(self, data: list[str]):
        instructions: set = set()

        for i in data:
            instructions.add((i,))
            self.graph[i] = set()

            for j in data:
                instructions.add((i, j))

                if i != j:
                    self.graph[i].add(j)

                for k in data:
                    instructions.add((i, j, k))

        self.instructions = instructions

    @staticmethod
    def make_math(instruction: str, input_value: str) -> str:
        instruction = instruction.replace('[', '').replace(']', '')

        if "*" in instruction:
            return str(
                int(input_value) * int(instruction.replace('*', ''))
            )

        elif "/" in instruction:
            return str(
                int(input_value) // int(instruction.replace('/', ''))
            )

        else:
            return '0'

    @staticmethod
    def backspace(input_value: str) -> str:
        return input_value[:-1] if (
            len(input_value) > 1 and input_value != '0'
        ) else '0'

    @staticmethod
    def to_octal(input_value: str) -> str:
        return str(oct(int(input_value))[2:])

    @staticmethod
    def switch_number(instruction: str, input_value: str) -> str:
        instruction = instruction.replace('[', '').replace(']', '')

        from_num = instruction.split('->')[0]
        to_num = instruction.split('->')[1]

        return input_value.replace(from_num.strip(), to_num.strip())

    @staticmethod
    def calculate(instruction: str, input_value: str) -> str:
        if '*' in instruction or '/' in instruction:
            return RhythmicFactory.make_math(instruction, input_value)

        elif '->' in instruction:
            return RhythmicFactory.switch_number(instruction, input_value)

        elif 'bksp' in instruction:
            return RhythmicFactory.backspace(input_value)

        elif '[oct]' in instruction:
            return RhythmicFactory.to_octal(input_value)

        else:
            return (
                input_value.replace('[', '').replace(']', '')
                + instruction.replace('[', '').replace(']', '')
            )

    def run(self):
        for instruction_set in self.instructions:
            result = '0'

            for instruction in instruction_set:
                result = self.calculate(instruction, result)

            if result != '0':
                self.result.add(int(result))

    @staticmethod
    def bfs(graph, start_value: int, first_instruction: str, max_depth: int):
        first_result = int(
            RhythmicFactory.calculate(first_instruction, str(start_value))
        )

        total = 0

        if 0 <= first_result <= 9999:
            total += first_result

        queue = deque([
            (first_result, first_instruction, None, 1)
        ])

        while queue:
            value, current_instruction, parent_instruction, depth = queue.popleft()

            if depth >= max_depth:
                continue

            for instruction in graph[current_instruction]:
                if instruction == parent_instruction:
                    continue

                result = int(
                    RhythmicFactory.calculate(instruction, str(value))
                )

                # print(result, instruction)

                if 0 <= result <= 9999:
                    total += result

                queue.append((
                    result,
                    instruction,
                    current_instruction,
                    depth + 1
                ))

        return total

    def big_run(self):
        result = 0
        # print(self.graph)

        for instruction in self.graph.keys():
            result += self.bfs(
                self.graph,
                start_value=0,
                first_instruction=instruction,
                max_depth=8
            )

        self.result2 = result



r = RhythmicFactory()

r.read_instructions(data)
# print(r.instructions)
r.run()
r.big_run()
print(sum(r.result), len(r.result), r.result2)
print(sorted(r.result))

print(35332647, 35332647 <= r.result2, r.result2)

def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body
    solution_1: int = 0
    solution_2: int = 0

    return solution_1, solution_2  # change variables to correct
                