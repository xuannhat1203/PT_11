import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y1 = x
y2 = x**2
y3 = x**3
fig, ax = plt.subplots()
ax.plot(x, y1, color="blue", label="y = x")
ax.plot(x, y2, color="red", label="y = x²")
ax.plot(x, y3, color="green", label="y = x³")
ax.set_title("Ba đường hàm số cơ bản")
ax.set_xlabel("Trục x")
ax.set_ylabel("Trục y")
ax.legend()
plt.show()
