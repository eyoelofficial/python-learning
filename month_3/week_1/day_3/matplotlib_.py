import matplotlib.pyplot as plt

day = [1,2,3,4,5]
prices = [100,102, 101, 105, 108]

fig, ax = plt.subplots(figsize=(10,4))
ax.plot(day,prices)
ax.set_title("tests")
ax.set_xlabel("x")
ax.set_ylabel("y")

plt.show()
#fig.savefig("test.png")
#plt.close(fig)