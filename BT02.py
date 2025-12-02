import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.linspace(0, 10, 100)

fig, ax = plt.subplots()
ax.scatter(x, y, marker='o')
ax.set_title("Biểu đồ đầu tay của Nhất Xuân")
ax.set_xlabel("Trục x")
ax.set_ylabel("Trục y")

ax.grid(True, linestyle="--")
plt.show()