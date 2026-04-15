import seaborn as sns
import matplotlib.pyplot as plt

sns.set_style("darkgrid")

x = [1, 2, 3, 4, 5]
y = [2, 5, 3, 6, 4]

plt.plot(x, y, linewidth=3)
plt.title("Line Chart with Style")
plt.show()

# ---

import seaborn as sns
import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D"]
values = [10, 20, 15, 25]

sns.barplot(x=categories, y=values, palette="viridis")

plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()