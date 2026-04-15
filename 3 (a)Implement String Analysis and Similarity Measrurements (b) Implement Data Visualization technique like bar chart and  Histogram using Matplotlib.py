def string_analysis(s1, s2):
    length1 = len(s1)
    length2 = len(s2)
    common = set(s1) & set(s2)
    similarity = len(common) / len(set(s1) | set(s2))

    print(length1, length2)
    print(common)
    print(similarity)

string_analysis("hello", "world")


# ----------------------

import matplotlib.pyplot as plt

data = [5, 7, 3, 8, 4, 6, 9, 2]

plt.bar(range(len(data)), data)
plt.show()

plt.hist(data)
plt.show()