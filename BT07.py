import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
data = np.random.rand(10, 10)

plt.figure(figsize=(8, 6))
sns.heatmap(data, annot=True, fmt=".2f", cmap="viridis", cbar=True)
plt.title("Heatmap của Ma trận 10x10")
plt.xlabel("Cột")
plt.ylabel("Hàng")
plt.show()
