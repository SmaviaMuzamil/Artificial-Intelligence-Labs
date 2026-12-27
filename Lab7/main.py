class Graph:
    def __init__(self):
        self.graph={}

    def addEdge(self,u,v):
        if u not in self.graph:
            self.graph[u]=[]

        if v not in self.graph:
            self.graph[v]=[]

        self.graph[u].append(v)

    def DLS(self,node,goal,limit):

        print(node,end=" ")

        if node==goal:
            return True

        if limit==0:
            return False

        for child in self.graph[node]:
            if self.DLS(child,goal,limit-1):
                return True

        return False


# Main Function
g=Graph()

g.addEdge('A','B')
g.addEdge('A','F')
g.addEdge('A','D')
g.addEdge('A','E')

g.addEdge('B','K')
g.addEdge('B','J')

g.addEdge('K','N')
g.addEdge('K','M')

g.addEdge('D','G')

g.addEdge('E','C')
g.addEdge('E','H')
g.addEdge('E','I')

g.addEdge('I','L')

print("Depth Limited Search:")

if g.DLS('A','G',2):
    print("\nGoal Found!")
else:
    print("\nGoal Not Found!")


#b)---------------------------
class Graph:
    def __init__(self):
        self.graph={}

    def addEdge(self,u,v):
        if u not in self.graph:
            self.graph[u]=[]
        if v not in self.graph:
            self.graph[v]=[]
        self.graph[u].append(v)

    def DLS(self,node,goal,limit):
        print(node,end=" ")

        if node==goal:
            return True

        if limit==0:
            return False

        for child in self.graph[node]:
            if self.DLS(child,goal,limit-1):
                return True

        return False

    def IDS(self,start,goal,max_depth):
        for depth in range(max_depth+1):
            print("\nDepth",depth,":")
            if self.DLS(start,goal,depth):
                print("\nGoal Found!")
                return
        print("\nGoal Not Found!")
        return

# Main
g = Graph()
g.addEdge('A','B')
g.addEdge('A','F')
g.addEdge('A','D')
g.addEdge('A','E')
g.addEdge('B','K')
g.addEdge('B','J')
g.addEdge('K','N')
g.addEdge('K','M')
g.addEdge('D','G')
g.addEdge('E','C')
g.addEdge('E','H')
g.addEdge('E','I')
g.addEdge('I','L')

print("IDS:")
g.IDS('A','G',3)