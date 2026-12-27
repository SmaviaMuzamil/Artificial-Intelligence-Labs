class Graph:
    def __init__(self):
        self.graph={}

    def add_edge(self,v,w):
        if v not in self.graph:
            self.graph[v]=[]
        if w not in self.graph:
            self.graph[w]=[]

        self.graph[v].append(w)

    def DFS(self,start,goal):
        stack=[start]
        visited=[]

        while stack:
            node=stack.pop()

            if node not in visited:
                visited.append(node)
                print(node,end=" ")

                if node==goal:
                    print("\nGoal node found!")
                    print("Path:", " -> ".join(visited))
                    return

                for neighbour in reversed(self.graph[node]):
                    if neighbour not in visited:
                        stack.append(neighbour)

        print("\nGoal node not found.")


g=Graph() #create graph object

g.add_edge('A', 'B')
g.add_edge('A', 'F')
g.add_edge('A', 'D')
g.add_edge('A', 'E')

g.add_edge('B', 'K')
g.add_edge('B', 'J')

g.add_edge('K', 'N')
g.add_edge('K', 'M')

g.add_edge('D', 'G')

g.add_edge('E', 'C')
g.add_edge('E', 'H')
g.add_edge('E', 'I')

g.add_edge('I', 'L')

print("DFS traversal starting from A    :")
g.DFS('A', 'Z')
