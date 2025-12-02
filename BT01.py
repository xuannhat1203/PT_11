import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = x**2 + 2*x

fig, ax = plt.subplots()
ax.plot(x, y, 'o')

ax.set_title("Biểu đồ đầu tay của Nhất Xuân")
ax.set_xlabel("Trục x")
ax.set_ylabel("Trục y")

ax.grid(True, linestyle="--")

plt.show()