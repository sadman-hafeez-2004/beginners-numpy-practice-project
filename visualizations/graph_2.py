import matplotlib.pyplot as plt

from src.main import days, precipitation

plt.figure(figsize=(12,6))

plt.plot(days, precipitation)

plt.title("Daily Precipitation")
plt.xlabel("Day")
plt.ylabel("Precipitation (mm)")

plt.grid(True)
plt.show()