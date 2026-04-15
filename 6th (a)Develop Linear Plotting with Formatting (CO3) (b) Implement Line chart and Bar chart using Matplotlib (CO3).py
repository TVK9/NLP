import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 15, 7, 20, 18]

plt.plot(x, y, linestyle='--', marker='o')
plt.title("Linear Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.grid(True)
plt.show()

# -----

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [5, 10, 15, 10, 5]

plt.plot(x, y)
plt.show()

plt.bar(x, y)
plt.show()