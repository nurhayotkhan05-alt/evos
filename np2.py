import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D

# Koordinatalar
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

# Tog' formulasi
Z = np.sin(np.sqrt(X**2 + Y**2)) * 3

# 3D chizma
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(
    X, Y, Z,
    cmap='terrain',
    edgecolor='none'
)

fig.colorbar(surface)

ax.set_title("NumPy 3D Mountain")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Height")

plt.show()


# - linspace() — koordinatalar yaratadi.
# - meshgrid() — koordinatalar tarmog'ini yaratadi.
# - sin() va sqrt() — matematik hisoblashlar.
# - plot_surface() — 3D sirt chizadi.
