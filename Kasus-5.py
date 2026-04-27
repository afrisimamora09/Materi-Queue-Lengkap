import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
from collections import deque

queue = deque()
agents = [0, 0]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_axis_off()

    # kedatangan
    if random.random() < 0.5:
        queue.append("P")

    # proses loket
    for i in range(len(agents)):
        if agents[i] > 0:
            agents[i] -= 1
        elif queue:
            queue.popleft()
            agents[i] = random.randint(2,4)

    # gambar antrian
    for i in range(len(queue)):
        ax.text(1 + i*0.5, 2.5, "O")

    # loket
    for i, a in enumerate(agents):
        status = "Busy" if a > 0 else "Free"
        ax.text(6 + i*2, 2.5, f"Loket {i+1}\n{status}",
                bbox=dict(facecolor='lightgreen'))

    ax.set_title("Simulasi Loket Bandara")

ani = animation.FuncAnimation(fig, update, frames=40, interval=800)
plt.show()