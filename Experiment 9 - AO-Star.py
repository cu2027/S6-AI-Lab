import math

class Node:
    def __init__(self, name, heuristic):
        self.name = name
        self.h = heuristic
        self.children = []   # (child_nodes, cost, type)
        self.cost = heuristic
        self.solved = False

    def add_child(self, nodes, cost, node_type):
        self.children.append((nodes, cost, node_type))


def ao_star(node):
    if not node.children:
        node.solved = True
        node.cost = 0
        return node.cost

    min_cost = math.inf
    best_children = None

    for children, cost, node_type in node.children:
        if node_type == "OR":
            child = children[0]
            total_cost = cost + child.h
        else:  # AND node
            total_cost = cost + sum(child.h for child in children)

        if total_cost < min_cost:
            min_cost = total_cost
            best_children = (children, cost, node_type)

    node.cost = min_cost

    children, cost, node_type = best_children
    if node_type == "OR":
        ao_star(children[0])
    else:
        for child in children:
            ao_star(child)

    node.solved = True
    return node.cost


# ---------------- MAIN ----------------

A = Node('A', 3)
B = Node('B', 2)
C = Node('C', 2)
D = Node('D', 0)

A.add_child([B, C], 1, "AND")
B.add_child([D], 1, "OR")
C.add_child([D], 1, "OR")

ao_star(A)

print("Minimum cost from A:", A.cost)
