import matplotlib.pyplot as plt

data = [10, 20, 20, 30, 30, 30, 40]

plt.hist(data)
plt.show()

labels = ["A", "B", "C"]
sizes = [30, 45, 25]

plt.pie(sizes, labels=labels)
plt.show()


# -------

import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])

m, b = np.polyfit(x, y, 1)
trend = m * x + b

plt.plot(x, y)
plt.plot(x, trend)
plt.title("Linear Trend Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()