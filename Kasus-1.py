import matplotlib.pyplot as plt
import matplotlib.animation as animation

queue = ["Doc1", "Doc2", "Doc3", "Doc4"]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_axis_off()

    ax.text(8, 2.5, "[PRINTER]", fontsize=12)

    for i, doc in enumerate(queue[frame:]):
        ax.text(1 + i*2, 2.5, doc, bbox=dict(facecolor='lightblue'))

    if frame < len(queue):
        ax.text(3, 1, f"Mencetak: {queue[frame]}")

ani = animation.FuncAnimation(fig, update, frames=len(queue), interval=1500, repeat=False)
plt.title("FIFO - Antrian Printer")
plt.show()