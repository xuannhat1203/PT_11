import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y1 = x
y2 = x**2

scatter_x = np.random.rand(50)
scatter_y = np.random.rand(50)

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot(x, y1)
axes[0, 0].set_title("Đồ thị y = x")

axes[0, 1].plot(x, y2)
axes[0, 1].set_title("Đồ thị y = x²")

axes[1, 0].scatter(scatter_x, scatter_y)
axes[1, 0].set_title("Scatter Plot 1")

axes[1, 1].scatter(scatter_x, scatter_y)
axes[1, 1].set_title("Scatter Plot 2")

plt.tight_layout()

plt.show()
