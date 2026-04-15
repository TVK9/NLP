import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 5, 3]

plt.plot(x, y)
plt.show()

plt.scatter(x, y)
plt.show()

# -------------

s = "hello world"

length = len(s)

if length > 10:
    print("Good")
else:
    print("Improve")