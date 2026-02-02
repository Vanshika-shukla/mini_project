import tkinter as tk
from collections import deque
import time

# GRID CONFIGURATION
ROWS = 5
COLS = 5
CELL_SIZE = 80

# 0 = free cell, 1 = obstacle
grid = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

# STATE SPACE NODE
class Node:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent

# BFS
def bfs():
    queue = deque()
    visited = set()
    root_node = Node(start[0], start[1])
    queue.append(root_node)
    visited.add(start)
    explored_nodes = []

    while queue:
        current = queue.popleft()
        explored_nodes.append((current.x, current.y))

        if (current.x, current.y) == goal:
            return current, explored_nodes

        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            nx, ny = current.x + dx, current.y + dy
            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny]==0 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(Node(nx, ny, current))
    return None, explored_nodes

# Non-recursive DFS
def dfs():
    stack = []
    visited = set()
    root_node = Node(start[0], start[1])
    stack.append(root_node)
    visited.add(start)
    explored_nodes = []

    parent_map = {(root_node.x, root_node.y): None}

    while stack:
        current = stack.pop()
        explored_nodes.append((current.x, current.y))

        if (current.x, current.y) == goal:
            # backtrack path
            path = []
            node = current
            while node:
                path.append((node.x, node.y))
                node = parent_map.get((node.x, node.y))
            return path[::-1], explored_nodes

        # add neighbors
        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            nx, ny = current.x + dx, current.y + dy
            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny]==0 and (nx, ny) not in visited:
                visited.add((nx, ny))
                neighbor = Node(nx, ny)
                stack.append(neighbor)
                parent_map[(nx, ny)] = current

    return [], explored_nodes

# PATH BACKTRACKING for BFS
def get_path(node):
    path = []
    while node:
        path.append((node.x, node.y))
        node = node.parent
    return path[::-1]

# TKINTER UI
root = tk.Tk()
root.title("Robot Path Finding")

canvas = tk.Canvas(root, width=COLS*CELL_SIZE, height=ROWS*CELL_SIZE)
canvas.pack()

# Label to show algorithm runtime
time_label = tk.Label(root, text="", font=("Arial", 12))
time_label.pack(pady=5)

# DRAW GRID
def draw_grid():
    canvas.delete("all")
    for i in range(ROWS):
        for j in range(COLS):
            color = "white" if grid[i][j]==0 else "black"
            canvas.create_rectangle(
                j*CELL_SIZE, i*CELL_SIZE,
                (j+1)*CELL_SIZE, (i+1)*CELL_SIZE,
                fill=color, outline="gray"
            )

# VISUALIZE TREE & PATH
def visualize(algorithm):
    draw_grid()

    # Measure algorithm runtime
    start_time = time.time()

    if algorithm == "BFS":
        goal_node, explored = bfs()
        path = get_path(goal_node) if goal_node else []
    elif algorithm == "DFS":
        path, explored = dfs()
    else:
        return

    end_time = time.time()
    elapsed_time = end_time - start_time

    # Update runtime label
    time_label.config(text=f"{algorithm} time taken: {elapsed_time:.6f} seconds")

    # Show explored nodes
    for x, y in explored:
        if (x, y) != start and (x, y) != goal:
            canvas.create_rectangle(
                y*CELL_SIZE, x*CELL_SIZE,
                (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
                fill="lightblue"
            )
        root.update()
        root.after(50)

    # Show path
    for x, y in path:
        canvas.create_rectangle(
            y*CELL_SIZE, x*CELL_SIZE,
            (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
            fill="yellow"
        )

    # Start & Goal
    sx, sy = start
    gx, gy = goal
    canvas.create_rectangle(sy*CELL_SIZE, sx*CELL_SIZE, (sy+1)*CELL_SIZE, (sx+1)*CELL_SIZE, fill="green")
    canvas.create_rectangle(gy*CELL_SIZE, gx*CELL_SIZE, (gy+1)*CELL_SIZE, (gx+1)*CELL_SIZE, fill="red")

# BUTTONS
btn_bfs = tk.Button(root, text="Run BFS", command=lambda: visualize("BFS"))
btn_bfs.pack(pady=5)
btn_dfs = tk.Button(root, text="Run DFS", command=lambda: visualize("DFS"))
btn_dfs.pack(pady=5)

root.mainloop()

