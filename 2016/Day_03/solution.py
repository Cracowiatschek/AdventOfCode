
name: str = "Day 3: Squares With Three Sides"

def check_triangle(a: int, b: int, c: int) -> bool:
    if a+b > c:
        return True
    else:
        return False

d = open("input.in").readlines()
correct_triangles: int = 0
first_column = []
second_column = []
third_column = []
for line in d:
    edges = line.split()
    edges_int = list(map(int, edges))
    edges_int.sort()

    if check_triangle(edges_int[0], edges_int[1], edges_int[2]):
        first_column.append(edges_int[0])
        second_column.append(edges_int[1])
        third_column.append(edges_int[2])
        correct_triangles += 1

# first_column.sort()
# second_column.sort()
# third_column.sort()
c = 0
# print(first_column, second_column, third_column)
a = 0
for i in range(len(first_column)//3):
    if i+2 < len(first_column):
        digits = [first_column[a] , first_column[a+1] , first_column[a+2]]
        digits.sort()
        if check_triangle(digits[0], digits[1], digits[2]):
            c+=1
    a+=3
a = 0
for i in range(len(second_column)//3):
    if i+2 < len(second_column):
        digits = [second_column[a], second_column[a + 1], second_column[a + 2]]
        digits.sort()
        if check_triangle(digits[0], digits[1], digits[2]):
            c+=1
    a+=3
a = 0
for i in range(len(third_column)//3):
    if i+2 < len(third_column):
        digits = [third_column[a], third_column[a + 1], third_column[a + 2]]
        digits.sort()
        if check_triangle(digits[0], digits[1], digits[2]):
            c+=1
    a+=3

print(c)

def output(data: list[str]) -> tuple:  # get solution outputs for framework
    correct_triangles: int = 0
    first_column = set()
    second_column = set()
    third_column = set()
    for line in data:
        edges = line.split()
        edges_int = list(map(int, edges))
        edges_int.sort()
        first_column.add(edges[0])
        second_column.add(edges[1])
        third_column.add(edges[2])
        if check_triangle(edges_int[0], edges_int[1], edges_int[2]):
            correct_triangles += 1

    first_column = list(first_column)
    second_column = list(second_column)
    third_column = list(third_column)
    first_column.sort()
    second_column.sort()
    third_column.sort()

    print(first_column, second_column, third_column)
    solution_1: int = 0
    solution_2: int = 0

    return solution_1, solution_2  # change variables to correct
                