from mpl_toolkits.mplot3d import Axes3D
import random as r
import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

N = int(input("Enter number of steps"))
t = int(input("Enter number of trials"))

L = []
for i in range(t):
    x = y = z = 0
    for j in range(N):
        cX, cY, cZ = r.choice([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
        x, y, z = x + cX, y + cY, z + cZ
    L += [np.array((x, y, z)),]

r_avg = 1/t*sum(L)
r_rms = 1/t*sum(i**2 for i in L)

m = list(list(list(None for i in range(-N, N+1)) for j in range(-N, N+1)) for k in range(-N, N+1))
for i in range(-N, N+1):
    for j in range(-N, N+1):
        for k in range(-N, N+1):
            count = 0
            for r in L:
                if r[0] == i and r[1] == j and r[2] == k:
                    count += 1
            m[N+i][N+j][N+k] = count
            
colors = [(0, 0, 0, 0), 'red']
cmap_transparent_red = LinearSegmentedColormap.from_list('TransparentRed', colors)

x = np.arange(-N, N+1, 1)
y = np.arange(-N, N+1, 1)
z = np.arange(-N, N+1, 1)
x, y, z = np.meshgrid(x, y, z)
p = np.array(m)
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x, y, z, c=p, cmap=cmap_transparent_red)
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.show()

print("The average displacement is ", r_avg)
print("The root mean square distance is", r_rms)
