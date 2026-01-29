import tkinter as tk
from collections import deque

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

start = (0, 0)   # Initial State
goal = (4, 4)    # Goal State


# STATE SPACE NODE

class Node:
    def __init__(self, x, y, parent=None):
        self.x = x              # state x-coordinate
        self.y = y              # state y-coordinate
        self.parent = parent    # parent node (tree link)


# BFS = STATE SPACE TREE

def bfs():
    queue = deque()
    visited = set()

    root = Node(start[0], start[1])
    queue.append(root)
    visited.add(start)

    explored_nodes = []  # for visualization

    while queue:
        current = queue.popleft()
        explored_nodes.append((current.x, current.y))

        # Goal test
        if (current.x, current.y) == goal:
            return current, explored_nodes

        # Operators (Up, Down, Left, Right)
        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            nx, ny = current.x + dx, current.y + dy

            # Constraints check
            if (0 <= nx < ROWS and 0 <= ny < COLS and
                grid[nx][ny] == 0 and (nx, ny) not in visited):

                visited.add((nx, ny))
                child = Node(nx, ny, current)
                queue.append(child)

    return None, explored_nodes


# PATH BACKTRACKING

def get_path(node):
    path = []
    while node:
        path.append((node.x, node.y))
        node = node.parent
    return path[::-1]


# TKINTER UI

root = tk.Tk()
root.title("State Space Tree - Robot Path Finding")

canvas = tk.Canvas(root,
                    width=COLS*CELL_SIZE,
                    height=ROWS*CELL_SIZE)
canvas.pack()


# DRAW GRID

def draw_grid():
    for i in range(ROWS):
        for j in range(COLS):
            color = "white"
            if grid[i][j] == 1:
                color = "black"
            canvas.create_rectangle(
                j*CELL_SIZE, i*CELL_SIZE,
                (j+1)*CELL_SIZE, (i+1)*CELL_SIZE,
                fill=color, outline="gray"
            )


# VISUALIZE TREE & PATH
def visualize():
    draw_grid()

    goal_node, explored = bfs()

    # Show explored states (state space tree expansion)
    for x, y in explored:
        canvas.create_rectangle(
            y*CELL_SIZE, x*CELL_SIZE,
            (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
            fill="lightblue"
        )
        root.update()
        root.after(200)

    # Show final path
    if goal_node:
        path = get_path(goal_node)
        for x, y in path:
            canvas.create_rectangle(
                y*CELL_SIZE, x*CELL_SIZE,
                (y+1)*CELL_SIZE, (x+1)*CELL_SIZE,
                fill="yellow"
            )

    # Start & Goal
    sx, sy = start
    gx, gy = goal

    canvas.create_rectangle(
        sy*CELL_SIZE, sx*CELL_SIZE,
        (sy+1)*CELL_SIZE, (sx+1)*CELL_SIZE,
        fill="green"
    )

    canvas.create_rectangle(
        gy*CELL_SIZE, gx*CELL_SIZE,
        (gy+1)*CELL_SIZE, (gx+1)*CELL_SIZE,
        fill="red"
    )


# BUTTON

btn = tk.Button(root, text="Run State Space Tree (BFS)",
                command=visualize)
btn.pack(pady=10)

root.mainloop()
