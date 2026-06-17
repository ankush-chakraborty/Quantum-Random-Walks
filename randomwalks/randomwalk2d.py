from mpl_toolkits import mplot3d
import random as r
import numpy as np
import math
import matplotlib.pyplot as plt

N = int(input("Enter number of steps"))
t = int(input("Enter number of trials"))

L = []
for i in range(t):
    x = y = 0
    for j in range(N):
        cX, cY = r.choice([[1, 0], [-1, 0], [0, 1], [0, -1]])
        x, y = x + cX, y + cY
    L += [np.array((x, y)),]

m = list(list(None for i in range(-N, N+1)) for j in range(-N, N+1))
for i in range(-N, N+1):
    for j in range(-N, N+1):
        count = 0
        for k in L:
            if k[0] == i and k[1] == j:
                count += 1
        m[N+i][N+j] = count/t

r_avg = 1/t*sum(L)
r_rms = 1/t*sum(i**2 for i in L)

x = np.arange(-N, N+1, 1)
y = np.arange(-N, N+1, 1)
x, y = np.meshgrid(x, y)
z = np.array(m)
fig = plt.figure()
ax = plt.axes(projection='3d')
ax.plot_surface(x, y, z, cmap='viridis', edgecolor='green')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Probability')
plt.show()

print("The average final position is ", r_avg)
print("The root mean squared distance is ", r_rms)
