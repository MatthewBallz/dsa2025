from collections import deque
from heapq import heappop, heappush
from math import inf


class Graph:
    def __init__(self, vertex_count, directed=False):
        self.directed = directed
        self.neighbors = {vertex: {} for vertex in range(1, vertex_count + 1)}

    def add_edge(self, start, end, weight=1):
        self.neighbors[start][end] = weight
        if not self.directed:
            self.neighbors[end][start] = weight

    def bfs(self, start):
        order = []
        visited = {start}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbor in self.neighbors[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order

    def dfs(self, start):
        order = []
        visited = set()

        def visit(vertex):
            visited.add(vertex)
            order.append(vertex)
            for neighbor in self.neighbors[vertex]:
                if neighbor not in visited:
                    visit(neighbor)

        visit(start)
        return order

    def euler_cycle(self):
        edge_count = sum(len(neighbors) for neighbors in self.neighbors.values())
        if self.directed:
            incoming = dict.fromkeys(self.neighbors, 0)
            for neighbors in self.neighbors.values():
                for neighbor in neighbors:
                    incoming[neighbor] += 1
            for vertex, neighbors in self.neighbors.items():
                if incoming[vertex] != len(neighbors):
                    return []
        else:
            if any(len(neighbors) % 2 for neighbors in self.neighbors.values()):
                return []
            edge_count //= 2

        unused = {vertex: neighbors.copy() for vertex, neighbors in self.neighbors.items()}
        start = next((vertex for vertex in unused if unused[vertex]), 1)
        stack = [start]
        cycle = []
        while stack:
            vertex = stack[-1]
            if unused[vertex]:
                neighbor, _ = unused[vertex].popitem()
                if not self.directed:
                    del unused[neighbor][vertex]
                stack.append(neighbor)
            else:
                cycle.append(stack.pop())

        if len(cycle) == edge_count + 1:
            return cycle[::-1]
        return []

    def hamilton_cycles(self):
        path = [1]
        cycles = []

        def search(vertex):
            if len(path) == len(self.neighbors):
                if 1 in self.neighbors[vertex] and (self.directed or path[1] < vertex):
                    cycles.append(path + [1])
                return
            for neighbor in self.neighbors[vertex]:
                if neighbor not in path:
                    path.append(neighbor)
                    search(neighbor)
                    path.pop()

        search(1)
        return cycles

    def _make_path(self, end, distances, parents):
        if distances[end] == inf:
            return None
        path = [end]
        while path[-1] in parents:
            path.append(parents[path[-1]])
        path.reverse()
        return path, distances[end]

    def dijkstra(self, start, end):
        distances = dict.fromkeys(self.neighbors, inf)
        distances[start] = 0
        parents = {}
        queue = [(0, start)]
        while queue:
            distance, vertex = heappop(queue)
            if distance != distances[vertex]:
                continue
            for neighbor, weight in self.neighbors[vertex].items():
                new_distance = distance + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    parents[neighbor] = vertex
                    heappush(queue, (new_distance, neighbor))
        return self._make_path(end, distances, parents)

    def bellman_ford(self, start, end):
        distances = dict.fromkeys(self.neighbors, inf)
        distances[start] = 0
        parents = {}
        for _ in range(len(self.neighbors) - 1):
            for vertex, neighbors in self.neighbors.items():
                if distances[vertex] == inf:
                    continue
                for neighbor, weight in neighbors.items():
                    new_distance = distances[vertex] + weight
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        parents[neighbor] = vertex
        return self._make_path(end, distances, parents)


def graph_menu(graph, start, end):
    while True:
        print(f"\n1. BFS из {start}\n2. DFS из {start}")
        print("3. Эйлеров цикл\n4. Гамильтоновы циклы")
        print(f"5. Дейкстра ({start} → {end})\n6. Беллман — Форд ({start} → {end})\n0. Назад")
        choice = input("> ").strip()
        if choice == "0":
            return
        if choice == "1":
            print(*graph.bfs(start))
        elif choice == "2":
            print(*graph.dfs(start))
        elif choice == "3":
            cycle = graph.euler_cycle()
            print(" → ".join(map(str, cycle)) if cycle else "Эйлерова цикла нет")
        elif choice == "4":
            cycles = graph.hamilton_cycles()
            for cycle in cycles:
                print(" → ".join(map(str, cycle)))
            if not cycles:
                print("Гамильтоновых циклов нет")
        elif choice in ("5", "6"):
            search = graph.dijkstra if choice == "5" else graph.bellman_ford
            result = search(start, end)
            if result is None:
                print("Пути нет")
            else:
                path, distance = result
                print(" → ".join(map(str, path)), f"(длина {distance})")
        else:
            print("Выберите пункт меню")


def main():
    directed = Graph(7, directed=True)
    for edge in (
        (1, 2, 3), (1, 3, 8), (1, 4, 4), (2, 3, 5), (2, 6, 6),
        (3, 5, 7), (3, 6, 6), (3, 7, 8), (4, 1, 4), (4, 3, 10),
        (4, 5, 9), (5, 7, 2), (6, 7, 4),
    ):
        directed.add_edge(*edge)

    undirected = Graph(8)
    for edge in (
        (1, 2, 8), (1, 4, 5), (1, 6, 9), (2, 3, 2), (2, 4, 1),
        (3, 5, 3), (3, 8, 10), (4, 5, 9), (4, 6, 3), (5, 7, 5),
        (5, 8, 6), (6, 7, 12), (7, 8, 7),
    ):
        undirected.add_edge(*edge)

    while True:
        print("\n1. Граф задания 4\n2. Граф заданий 5 и 6\n0. Выход")
        choice = input("> ").strip()
        if choice == "1":
            graph_menu(directed, 1, 6)
        elif choice == "2":
            graph_menu(undirected, 3, 6)
        elif choice == "0":
            return
        else:
            print("Выберите пункт меню")


if __name__ == "__main__":
    main()
