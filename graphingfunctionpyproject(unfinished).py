import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
plt.plot("Years since 1958", "Atmospheric PPM", marker="o", label="Measured atmospheric PPM")
plt.title("Atmospheric PPM at Mauna Koa as a function of years since 1958")
plt.xlabel("Years since 1958")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.legend()
plt.show()

