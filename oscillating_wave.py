import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
y = input("choose a frequency: ")
y = int(y)
x = np.linspace(0, 2 * np.pi, 1000)
fig, ax = plt.subplots()
line, = ax.plot(x, np.sin(x))
ax.set_ylim(-1.5, 1.5)
ax.set_xlim(0, 2 * np.pi)
ax.set_title("Oscillating Sine Wave")
def update(frame):
    line.set_ydata(np.sin(x - frame / 10)) 
    return line,
ani = FuncAnimation(fig, update, frames=200, interval= y)

plt.show()
