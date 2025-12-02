import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


x = np.linspace(0, 1000, 1000)

fig, ax = plt.subplots()
ax.hist(x, bins=30)
ax.set_title("Biểu đồ đầu tay của Nhất Xuân")
ax.set_xlabel("Giá trị")
ax.set_ylabel("Tần suất")
plt.show()