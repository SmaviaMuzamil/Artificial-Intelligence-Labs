#minmax-------------
class Node:
    def __init__(self, name, value=None):
        self.name = name
        self.value = value
        self.children = []

    def add_child(self, child):
        self.children.append(child)


def minimax(node, maximizingPlayer):

    if len(node.children) == 0:
        return node.value

    if maximizingPlayer:
        bestValue = float('-inf')

        for child in node.children:
            value = minimax(child, False)
            bestValue = max(bestValue, value)

        return bestValue

    else:
        bestValue = float('inf')

        for child in node.children:
            value = minimax(child, True)
            bestValue = min(bestValue, value)

        return bestValue


# Creating leaf nodes
H = Node('H', -1)
I = Node('I', 4)
J = Node('J', 2)
K = Node('K', 6)
L = Node('L', -3)
M = Node('M', -5)
N = Node('N', 0)
O = Node('O', 7)

# Creating parent nodes
D = Node('D')
E = Node('E')
F = Node('F')
G = Node('G')

D.add_child(H)
D.add_child(I)

E.add_child(J)
E.add_child(K)

F.add_child(L)
F.add_child(M)

G.add_child(N)
G.add_child(O)

# Creating upper-level nodes
B = Node('B')
C = Node('C')
A = Node('A')

B.add_child(D)
B.add_child(E)

C.add_child(F)
C.add_child(G)

A.add_child(B)
A.add_child(C)


# Main program
result = minimax(A, True)

print("Minimax Algorithm")
print("Optimal Value:", result)

#alpha beta pruning
class Node:
    def __init__(self, name, value=None):
        self.name = name
        self.value = value
        self.children = []

    def add_child(self, child):
        self.children.append(child)


def alphaBeta(node, alpha, beta, maximizingPlayer):

    if len(node.children) == 0:
        return node.value

    if maximizingPlayer:
        bestValue = float('-inf')

        for child in node.children:
            value = alphaBeta(child, alpha, beta, False)

            bestValue = max(bestValue, value)
            alpha = max(alpha, bestValue)

            if beta <= alpha:
                break

        return bestValue

    else:
        bestValue = float('inf')

        for child in node.children:
            value = alphaBeta(child, alpha, beta, True)

            bestValue = min(bestValue, value)
            beta = min(beta, bestValue)

            if beta <= alpha:
                break

        return bestValue


# Creating leaf nodes
H = Node('H', 3)
I = Node('I', 5)
J = Node('J', 6)
K = Node('K', 9)
L = Node('L', 1)
M = Node('M', 2)
N = Node('N', 0)
O = Node('O', -1)

# Creating parent nodes
D = Node('D')
E = Node('E')
F = Node('F')
G = Node('G')

D.add_child(H)
D.add_child(I)

E.add_child(J)
E.add_child(K)

F.add_child(L)
F.add_child(M)

G.add_child(N)
G.add_child(O)

# Creating upper-level nodes
B = Node('B')
C = Node('C')
A = Node('A')

B.add_child(D)
B.add_child(E)

C.add_child(F)
C.add_child(G)

A.add_child(B)
A.add_child(C)


# Main program
result = alphaBeta(A, float('-inf'),
                   float('inf'), True)

print("Alpha-Beta Pruning")
print("Optimal Value:", result)
