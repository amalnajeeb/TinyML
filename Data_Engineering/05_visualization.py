import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../Datasets/dataset.csv")

# Plot accelerometer signals
plt.figure(figsize=(12,5))
plt.plot(df["Gx"], label="ax")
plt.plot(df["Gy"], label="ay")
plt.plot(df["Gz"], label="az")

plt.title("Gyroscope Signals")
plt.xlabel("Sample Number")
plt.ylabel("Positon")
plt.legend()
plt.grid(True)

plt.show()