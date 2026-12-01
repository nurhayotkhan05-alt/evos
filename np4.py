import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

def update(frame):
    ax.clear()

    Z = np.sin(np.sqrt(X**2 + Y**2) - frame * 0.2)

    ax.plot_surface(
        X, Y, Z,
        cmap='cool',
        edgecolor='none'
    )

    ax.set_zlim(-1, 1)
    ax.set_title("NumPy Wave Animation")

animation = FuncAnimation(
    fig,
    update,
    frames=60,
    interval=50
)

plt.close()

HTML(animation.to_jshtml())
