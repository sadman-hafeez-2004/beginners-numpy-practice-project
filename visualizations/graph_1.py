import matplotlib.pyplot as plt

from src.main import days, temp_max

plt.figure(figsize=(12,5))

plt.plot(days, temp_max)

plt.title("Daily Maximum Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")

plt.grid(True)
plt.show()