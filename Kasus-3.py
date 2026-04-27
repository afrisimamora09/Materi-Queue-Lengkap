import matplotlib.pyplot as plt
import matplotlib.animation as animation

patients = [("Budi",3),("Ani",0),("Citra",2),("Dedi",0),("Eka",1)]
patients.sort(key=lambda x: x[1])

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_axis_off()

    for i, (name, prio) in enumerate(patients[frame:]):
        ax.text(1 + i*2, 2.5, f"{name}(P{prio})", 
                bbox=dict(facecolor='orange'))

    if frame < len(patients):
        ax.text(3, 1, f"Dilayani: {patients[frame][0]}")

ani = animation.FuncAnimation(fig, update, frames=len(patients), interval=1500, repeat=False)
plt.title("Priority Queue - Rumah Sakit")
plt.show()