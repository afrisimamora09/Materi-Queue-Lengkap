import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque

graph = {
    "A": ["B","C","D"],
    "B": ["E"],
    "C": ["F"],
    "D": ["G"],
    "E": [], "F": [], "G": []
}

pos = {
    "A": (0,1),
    "B": (-1,0),
    "C": (0,0),
    "D": (1,0),
    "E": (-1,-1),
    "F": (0,-1),
    "G": (1,-1)
}

visited = []
queue = deque(["A"])

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    ax.set_axis_off()

    if queue:
        node = queue.popleft()
        visited.append(node)

        for n in graph[node]:
            if n not in visited and n not in queue:
                queue.append(n)

    # edges
    for node in graph:
        for n in graph[node]:
            x1,y1 = pos[node]
            x2,y2 = pos[n]
            ax.plot([x1,x2],[y1,y2])

    # nodes
    for node, (x,y) in pos.items():
        color = "green" if node in visited else "lightgray"
        ax.scatter(x, y, s=500)
        ax.text(x, y, node, ha='center', va='center', color=color)

    ax.set_title("BFS Traversal")

ani = animation.FuncAnimation(fig, update, frames=7, interval=1200, repeat=False)
plt.show()