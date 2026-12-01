import numpy as np
import matplotlib.pyplot as plt

width, height = 1000, 1000

x = np.linspace(-2, 1, width)
y = np.linspace(-1.5, 1.5, height)

X, Y = np.meshgrid(x, y)

C = X + 1j * Y
Z = np.zeros_like(C)

iterations = 80
image = np.zeros(C.shape)

for i in range(iterations):
    Z = Z**2 + C
    mask = np.abs(Z) < 2
    image[mask] = i

plt.figure(figsize=(10, 10))

plt.imshow(
    image,
    cmap='magma',
    extent=[-2, 1, -1.5, 1.5]
)

plt.title("Mandelbrot Fractal")
plt.axis("off")
plt.show()
