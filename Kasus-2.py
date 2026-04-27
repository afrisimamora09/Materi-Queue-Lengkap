import matplotlib.pyplot as plt
import matplotlib.animation as animation
import math

names = ["Ani", "Budi", "Citra", "Dedi", "Eka"]
num = 3

current = 0
count = 0

fig, ax = plt.subplots()

def get_pos(n):
    return [(math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)) for i in range(n)]

def update(frame):
    global current, count, names

    ax.clear()
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_axis_off()

    if len(names) > 1:
        count += 1

        if count == num:
            names.pop(current)
            count = 0
            current = current % len(names)
        else:
            current = (current + 1) % len(names)

    pos = get_pos(len(names))

    for i, name in enumerate(names):
        x, y = pos[i]
        color = 'red' if i == current else 'lightgray'
        ax.text(x, y, name, bbox=dict(facecolor=color), ha='center')

    if len(names) == 1:
        ax.text(0, 0, f"Pemenang:\n{names[0]}", fontsize=14, ha='center')

ani = animation.FuncAnimation(fig, update, frames=30, interval=800, repeat=False)
plt.title("Hot Potato (Circular Queue)")
plt.show()