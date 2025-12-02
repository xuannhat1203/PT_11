import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

np.random.seed(42)
days = pd.date_range(start="2025-12-01", periods=30)
temperature = 20 + np.random.randn(30).cumsum() * 0.5  

df = pd.DataFrame({"Date": days, "Temperature": temperature})

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["Date"], df["Temperature"], marker='o', label="Nhiệt độ hàng ngày")

slope, intercept, _, _, _ = linregress(range(len(df)), df["Temperature"])
trend = intercept + slope * np.arange(len(df))
ax.plot(df["Date"], trend, color='red', linestyle='--', label="Trendline")

spike_threshold = 1.5  
spikes = df["Temperature"].diff().abs() > spike_threshold
ax.scatter(df["Date"][spikes], df["Temperature"][spikes], color='orange', s=100, label="Spike")

special_dates = [df["Date"].iloc[4], df["Date"].iloc[15], df["Date"].iloc[25]]
ax.scatter(special_dates, df["Temperature"][[4,15,25]], color='green', s=100, marker='D', label="Special Date")

ax.set_title("Phân tích dữ liệu nhiệt độ theo thời gian")
ax.set_xlabel("Ngày")
ax.set_ylabel("Nhiệt độ (°C)")
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
