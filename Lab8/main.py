class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, cost):
        if u not in self.graph:
            self.graph[u] = {}

        if v not in self.graph:
            self.graph[v] = {}

        self.graph[u][v] = cost
        self.graph[v][u] = cost


def greedy(graph, start, goal, h):
    open_list = [start]
    visited = []
    parent = {start: None}

    while open_list:
        current = min(open_list, key=lambda n: h[n])
        open_list.remove(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path

        visited.append(current)

        for neighbor in graph.graph[current]:
            if neighbor not in visited and neighbor not in open_list:
                parent[neighbor] = current
                open_list.append(neighbor)

    return None


def astar(graph, start, goal, h):
    open_list = [start]
    closed_list = []
    g = {start: 0}
    parent = {start: None}

    while open_list:
        current = min(open_list, key=lambda n: g[n] + h[n])
        open_list.remove(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path, g[goal]

        closed_list.append(current)

        for neighbor, cost in graph.graph[current].items():
            new_cost = g[current] + cost

            if neighbor in g and new_cost >= g[neighbor]:
                continue

            g[neighbor] = new_cost
            parent[neighbor] = current

            if neighbor in closed_list:
                closed_list.remove(neighbor)

            if neighbor not in open_list:
                open_list.append(neighbor)

    return None, None


# Main Program
g = Graph()

g.add_edge('Arad', 'Zerind', 75)
g.add_edge('Arad', 'Sibiu', 140)
g.add_edge('Arad', 'Timisoara', 118)
g.add_edge('Zerind', 'Oradea', 71)
g.add_edge('Oradea', 'Sibiu', 151)
g.add_edge('Sibiu', 'Fagaras', 99)
g.add_edge('Sibiu', 'Rimnicu Vilcea', 80)
g.add_edge('Timisoara', 'Lugoj', 111)
g.add_edge('Lugoj', 'Mehadia', 70)
g.add_edge('Mehadia', 'Drobeta', 75)
g.add_edge('Drobeta', 'Craiova', 120)
g.add_edge('Craiova', 'Rimnicu Vilcea', 146)
g.add_edge('Craiova', 'Pitesti', 138)
g.add_edge('Rimnicu Vilcea', 'Pitesti', 97)
g.add_edge('Fagaras', 'Bucharest', 211)
g.add_edge('Pitesti', 'Bucharest', 101)
g.add_edge('Bucharest', 'Giurgiu', 90)
g.add_edge('Bucharest', 'Urziceni', 85)
g.add_edge('Urziceni', 'Hirsova', 98)
g.add_edge('Hirsova', 'Eforie', 86)
g.add_edge('Urziceni', 'Vaslui', 142)
g.add_edge('Vaslui', 'Iasi', 92)
g.add_edge('Iasi', 'Neamt', 87)

h = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160,
    'Drobeta': 242, 'Eforie': 161, 'Fagaras': 176,
    'Giurgiu': 77, 'Hirsova': 151, 'Iasi': 226,
    'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234,
    'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193,
    'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80,
    'Vaslui': 199, 'Zerind': 374
}

start = 'Arad'
goal = 'Bucharest'

print("Greedy Best First Search")
path = greedy(g, start, goal, h)
print("Path:", " -> ".join(path))

print("\nA* Search")
path, cost = astar(g, start, goal, h)
print("Path:", " -> ".join(path))
print("Total Cost:", cost)


#task3-----------8 Puzzle Problem
initial = (1, 2, 3,
           5, 6, 0,
           7, 8, 4)

goal = (1, 2, 3,
        5, 8, 6,
        0, 7, 4)


def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count

def get_neighbors(state):
    neighbors = []
    empty = state.index(0)
    moves = [-3, 3, -1, 1]
    for move in moves:
        new = empty + move
        if 0 <= new < 9:
            if abs(empty // 3 - new // 3) + abs(empty % 3 - new % 3) == 1:
                board = list(state)
                board[empty], board[new] = board[new], board[empty]

                neighbors.append(tuple(board))

    return neighbors


def astar(initial, goal):
    open_list = [(heuristic(initial), 0, initial)]
    parent = {initial: None}
    cost = {initial: 0}

    while open_list:
        current = min(open_list)
        open_list.remove(current)

        f, g, state = current

        if state == goal:
            path = []

            while state is not None:
                path.append(state)
                state = parent[state]

            path.reverse()
            return path

        for neighbor in get_neighbors(state):
            new_cost = g + 1

            if new_cost < cost.get(neighbor, 999999):
                cost[neighbor] = new_cost
                parent[neighbor] = state

                f = new_cost + heuristic(neighbor)
                open_list.append((f, new_cost, neighbor))

    return None


path = astar(initial, goal)

if path:
    for i, state in enumerate(path):
        print("Step", i)

        for j in range(0, 9, 3):
            print(state[j:j+3])

        print()

    print("Goal Reached!")
    print("Total Moves:", len(path) - 1)

else:
    print("No solution found")