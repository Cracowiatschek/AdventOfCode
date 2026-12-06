from collections import defaultdict, deque

name: str = "Day 6: Obscured Airfield"

def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def graph_centrality(graph):
    centralities = {}

    for node in list(graph):
        distances = bfs(graph, node)

        if len(distances) != len(graph):
            raise ValueError("Graph is disconnected")

        total_distance = sum(distances.values())

        centralities[node] = (
            (len(graph) - 1) / total_distance
        )

    most_central = max(
        centralities,
        key=centralities.get
    )

    return most_central, centralities

data = open("input.in").read().split('\n')
graph = defaultdict(set)
print(data)
for connection in data:
    graph[connection[0]].add(connection[1])
    node, neighbors = connection.split("-")

    for neighbor in neighbors:
        graph[node].add(neighbor)
        graph[neighbor].add(node)

most_central, centralities = graph_centrality(graph)
print(most_central,'\n', centralities)

def output(data: list[str]) -> tuple:  # get solution outputs for framework
    # solution body

    solution_1: int = 0
    solution_2: int = 0

    return solution_1, solution_2  # change variables to correct
                