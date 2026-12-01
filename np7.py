import numpy as np
import matplotlib.pyplot as plt

u = np.linspace(0, 2*np.pi, 100)
v = np.linspace(0, np.pi, 100)

X = 2 * np.outer(np.cos(u), np.sin(v))
Y = 2 * np.outer(np.sin(u), np.sin(v))
Z = 2 * np.outer(np.ones(np.size(u)), np.cos(v))

fig = plt.figure(figsize=(9, 9))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(
    X, Y, Z,
    cmap='ocean',
    edgecolor='none'
)

ax.set_title("3D Plnaet")
ax.set_box_aspect([1, 1, 1])

plt.show()
