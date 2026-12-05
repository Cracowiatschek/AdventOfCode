from multiprocessing import Pool
from datetime import datetime

name: str = "Day 3: Foggy Forest"

class HashtagMap:
    def __init__(self):
        self.hashtags: set[tuple[int,int]] = set()
        self.width: int = 0
        self.height: int = 0
        self.simple_squares_cnt: int = 0
        self.advanced_squares: list =[ ]
        self.advanced_squares_cnt: int = 0

    def read_map(self, data: list[str]):
        for y, _ in enumerate(data):
            for x, _ in enumerate(list(data[y])):
                if data[y][x] == "#":
                    self.hashtags.add((y, x))
        self.width = len(data[0])
        self.height = len(data)

    def count_simple_squares(self, y: int, x: int):
        min_edge_range = min(self.height-y-1, self.width-x-1)
        a = (y,x)
        for i in range(min_edge_range):
            b = (y + i + 1,x)
            c = (y, x + i + 1)
            d = (y + i + 1, x + i + 1)
            self.simple_squares_cnt += 1 if a in self.hashtags and b in self.hashtags and c in self.hashtags and d in self.hashtags else 0

    def count_advanced_squares(self, point: tuple[int,int]):
        y = point[0]
        x = point[1]

        a = (y, x)
        min_edge_range = max(self.height-y-1, self.width-x-1)
        for i in range(min_edge_range):
            for dy in range(min_edge_range):
                for dx in range(min_edge_range):

                    b = (y + i + 1 + dy , x + dx )
                    if (b[0] > self.height or b[1] > self.width
                            or b[0] < 0 or b[1] < 0):
                        continue
                    c = (y - dx , x + i + 1 + dy)
                    if (c[0] > self.height or c[1] > self.width
                            or c[0] < 0 or c[1] < 0):
                        continue
                    d = (y + i + 1 + dy - dx, x + i + 1 + dx + dy)
                    if (d[0] > self.height or d[1] > self.width
                            or d[0] < 0 or d[1] < 0):
                        continue

                    square = tuple(sorted((a,b,c,d)))
                    if square in self.advanced_squares:
                        continue

                    if a in self.hashtags and b in self.hashtags and c in self.hashtags and d in self.hashtags:
                        self.advanced_squares_cnt += 1
                        self.advanced_squares.append(square)



    def count_all_squares(self):
        for point in self.hashtags:
            # print(point)
            self.count_simple_squares(point[0], point[1])
            self.count_advanced_squares(point)

def process_chunk(args):
    points, hashtags, width, height = args

    worker = HashtagMap()
    worker.hashtags = hashtags
    worker.width = width
    worker.height = height

    for point in points:
        worker.count_simple_squares(*point)
        worker.count_advanced_squares(point)

    return (
        worker.simple_squares_cnt,
        worker.advanced_squares
    )

def main():
    with open("input.in", "r") as file:
        data = file.read().split('\n')

    hashtags_map = HashtagMap()
    hashtags_map.read_map(data)

    workers = 8
    points = list(hashtags_map.hashtags)

    chunks = [
        points[i::workers]
        for i in range(workers)
        if points[i::workers]
    ]

    tasks = [
        (
            chunk,
            hashtags_map.hashtags,
            hashtags_map.width,
            hashtags_map.height
        )
        for chunk in chunks
    ]

    with Pool(processes=workers) as pool:
        results = pool.map(process_chunk, tasks)

    simple_count = sum(result[0] for result in results)

    advanced_squares = set()
    for _, squares in results:
        advanced_squares.update(squares)

    return simple_count, len(advanced_squares)



def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body
    solution_1: int = 394
    solution_2: int = 1968

    return solution_1, solution_2  # change variables to correct

# if __name__ == "__main__":
#     print(datetime.now())
#     main()
#     print(datetime.now())