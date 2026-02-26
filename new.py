import tkinter as tk
from collections import deque
import heapq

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
    def __init__(self, x, y, parent=None, g=0, h=0):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f


# ---------------- BFS ----------------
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


# ---------------- DFS ----------------
all_paths = []

def dfs_backtrack(node, path, visited):
    if (node.x, node.y) == goal:
        all_paths.append(path.copy())
        return
    for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
        nx, ny = node.x + dx, node.y + dy
        if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny]==0 and (nx, ny) not in visited:
            visited.add((nx, ny))
            path.append((nx, ny))
            dfs_backtrack(Node(nx, ny, node), path, visited)
            path.pop()
            visited.remove((nx, ny))

def dfs():
    global all_paths
    all_paths = []
    visited = set([start])
    dfs_backtrack(Node(start[0], start[1]), [start], visited)

    if all_paths:
        shortest_path = min(all_paths, key=lambda p: len(p))
        explored_nodes = list(set(cell for path in all_paths for cell in path))
        return shortest_path, explored_nodes
    return [], []


# ---------------- A* ----------------
def heuristic(x, y):
    return abs(x - goal[0]) + abs(y - goal[1])

def astar():
    open_list = []
    visited = set()
    explored_nodes = []

    start_node = Node(start[0], start[1], None, 0, heuristic(*start))
    heapq.heappush(open_list, start_node)

    while open_list:
        current = heapq.heappop(open_list)

        if (current.x, current.y) in visited:
            continue

        visited.add((current.x, current.y))
        explored_nodes.append((current.x, current.y))

        if (current.x, current.y) == goal:
            return current, explored_nodes

        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            nx, ny = current.x + dx, current.y + dy
            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny]==0:
                g = current.g + 1
                h = heuristic(nx, ny)
                heapq.heappush(open_list, Node(nx, ny, current, g, h))

    return None, explored_nodes


# ---------------- MINIMAX ----------------
def minimax(depth, is_max):
    # Sample static game tree values
    scores = [3, 5, 2, 9, 12, 5, 23, 23]

    if depth == 3:
        return scores.pop(0)

    if is_max:
        return max(minimax(depth+1, False),
                   minimax(depth+1, False))
    else:
        return min(minimax(depth+1, True),
                   minimax(depth+1, True))


# ---------------- PATH BACKTRACK ----------------
def get_path(node):
    path = []
    while node:
        path.append((node.x, node.y))
        node = node.parent
    return path[::-1]


# ---------------- TKINTER UI ----------------
root = tk.Tk()
root.title("State Space Tree - AI Algorithms")

canvas = tk.Canvas(root, width=COLS*CELL_SIZE, height=ROWS*CELL_SIZE)
canvas.pack()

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

def visualize(algorithm):
    draw_grid()

    algos = {
        "BFS": bfs,
        "DFS": dfs,
        "A*": astar
    }

    if algorithm == "MINIMAX":
        result = minimax(0, True)
        print("Best value from Minimax:", result)
        return

    if algorithm == "DFS":
        path, explored = dfs()
    else:
        goal_node, explored = algos[algorithm]()
        path = get_path(goal_node) if goal_node else []

    # explored nodes
    for x, y in explored:
        if (x,y) != start and (x,y) != goal:
            canvas.create_rectangle(
                y*CELL_SIZE, x*CELL_SIZE,
                (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
                fill="lightblue"
            )
        root.update()
        root.after(50)

    # final path
    for x, y in path:
        canvas.create_rectangle(
            y*CELL_SIZE, x*CELL_SIZE,
            (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
            fill="yellow"
        )

    # start and goal
    sx, sy = start
    gx, gy = goal
    canvas.create_rectangle(sy*CELL_SIZE, sx*CELL_SIZE,
                            (sy+1)*CELL_SIZE, (sx+1)*CELL_SIZE,
                            fill="green")
    canvas.create_rectangle(gy*CELL_SIZE, gx*CELL_SIZE,
                            (gy+1)*CELL_SIZE, (gx+1)*CELL_SIZE,
                            fill="red")


# BUTTONS
tk.Button(root, text="Run BFS", command=lambda: visualize("BFS")).pack(pady=5)
tk.Button(root, text="Run DFS", command=lambda: visualize("DFS")).pack(pady=5)
tk.Button(root, text="Run A*", command=lambda: visualize("A*")).pack(pady=5)
tk.Button(root, text="Run Minimax", command=lambda: visualize("MINIMAX")).pack(pady=5)

root.mainloop()