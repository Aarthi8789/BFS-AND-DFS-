import networkx as nx
import matplotlib.pyplot as plt
import time
from collections import deque
from typing import Optional

class TreeNode:
    def __init__(self, value: int):
        self.value: int = value
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None

def create_tree() -> Optional[TreeNode]:
    """Creates a binary tree based on user input (level-order)."""
    print("\nEnter the values for the binary tree level by level (use 'None' for empty nodes):")
    values = input("Enter values separated by spaces: ").split()

    if not values or values[0].lower() == "none":
        return None

    values = [None if v.lower() == "none" else int(v) for v in values]
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        if index < len(values) and values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)
        index += 1

        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)
        index += 1

    return root

def build_graph(graph: nx.DiGraph, node: Optional[TreeNode], pos: dict, x: float = 0, y: float = 0, layer: int = 1, spacing: float = 1.5):
    """ Recursively build a tree graph with fixed positions. """
    if node:
        graph.add_node(node.value)
        pos[node.value] = (x, y) # Store positions

        if node.left:
            graph.add_edge(node.value, node.left.value)
            build_graph(graph, node.left, pos, x - spacing / layer, y - 1, layer + 1)

        if node.right:
            graph.add_edge(node.value, node.right.value)
            build_graph(graph, node.right, pos, x + spacing / layer, y - 1, layer + 1)

def visualize_tree(graph: nx.DiGraph, pos: dict, visited_nodes: set[int], current_node: Optional[int] = None, found: bool = False):
    """ Draws the tree with updated colors in a single frame without erasing. """
    plt.clf() # Clear previous frame but keep figure

    # Define colors for nodes
    node_colors = []
    for node in graph.nodes:
        if node == current_node:
            node_colors.append("yellow" if found else "red") # Found (yellow) or checking (red)
        elif node in visited_nodes:
            node_colors.append("green") # Processed nodes
        else:
            node_colors.append("gray") # Unvisited nodes

    nx.draw(graph, pos, with_labels=True, node_color=node_colors, edge_color="black",
            node_size=2000, font_size=12, arrows=False)

    plt.title("Binary Tree Search Visualization")
    plt.pause(1) # Pause for animation

def bfs_search(root: Optional[TreeNode], target: int) -> bool:
    """ Performs Breadth-First Search (BFS) and visualizes it. """
    if not root:
        return False

    queue = deque([root])
    visited = set()
    graph = nx.DiGraph()
    pos = {}

    build_graph(graph, root, pos)

    plt.ion() # Enable interactive mode
    plt.figure(figsize=(8, 6)) # Keep the same figure open

    while queue:
        node = queue.popleft()
        visited.add(node.value)
        found = (node.value == target)
        visualize_tree(graph, pos, visited, node.value, found)

        if found:
            print(f"\nFound {target} in BFS!")
            time.sleep(2)
            plt.ioff()
            visualize_tree(graph, pos, visited, node.value, True)
            plt.show()
            return True

        time.sleep(1)

        if node.left and node.left.value not in visited:
            queue.append(node.left)
        if node.right and node.right.value not in visited:
            queue.append(node.right)

    plt.ioff()
    print(f"\n {target} not found in BFS.")
    return False

def dfs_search(root: Optional[TreeNode], target: int) -> bool:
    """ Performs Depth-First Search (DFS) and visualizes it. """
    if not root:
        return False

    stack = [root]
    visited = set()
    graph = nx.DiGraph()
    pos = {}

    build_graph(graph, root, pos)

    plt.ion()
    plt.figure(figsize=(8, 6))

    while stack:
        node = stack.pop()
        visited.add(node.value)
        found = (node.value == target)
        visualize_tree(graph, pos, visited, node.value, found)

        if found:
            print(f"\n Found {target} in DFS!")
            time.sleep(2)
            plt.ioff()
            visualize_tree(graph, pos, visited, node.value, True)
            plt.show()
            return True

        time.sleep(1)

        # Push right first so left is processed first (LIFO)
        if node.right and node.right.value not in visited:
            stack.append(node.right)
        if node.left and node.left.value not in visited:
            stack.append(node.left)

    plt.ioff()
    print(f"\n {target} not found in DFS.")
    return False


if __name__ == "__main__":
    root = create_tree()
    if root:
        try:
            search_value = int(input("\nEnter the value to search: "))
            search_method = input("Choose search method (BFS/DFS): ").strip().lower()

            if search_method == "bfs":
                bfs_search(root, search_value)
            elif search_method == "dfs":
                dfs_search(root, search_value)
            else:
                print("Invalid search method. Please enter 'BFS' or 'DFS'.")
        except ValueError:
            print("Please enter a valid integer for the search value.")
    else:
        print("No valid tree entered.")
