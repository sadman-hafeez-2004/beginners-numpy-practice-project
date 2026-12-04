import matplotlib.pyplot as plt

from src.main import days, temp_max, temp_min

plt.figure(figsize=(14, 12))

plt.plot(days, temp_max, label="Maximum Temperature")
plt.plot(days, temp_min, label="Minimum Temperature")

plt.title("Maximum vs Minimum Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")

plt.legend()
plt.grid(True)

plt.show()
