import numpy as np
import math as m
import matplotlib.pyplot as plt
from qrw import qrw2d

n = int(input("Number of steps: "))
p = 2*n + 3

s1 = np.array([1, 0])
s2 = np.array([0, 1])

e1 = np.outer(s1, s1)
e2 = np.outer(s1, s2)
e3 = np.outer(s2, s1)
e4 = np.outer(s2, s2)

H = 1/m.sqrt(2)*(e1 + e2 + e3 - e4)
H2 = np.kron(H, H)

coin1 = s1
coin2 = s1

Z = qrw2d(coin1, coin2, H2, n, p)

limits = [(1-p)/2, (p+1)/2, (1-p)/2, (p+1)/2]
plt.imshow(Z, extent=limits, cmap='gray', origin='lower')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

x = np.arange((1-p)/2, (p+1)/2, 1)
y = np.arange((1-p)/2, (p+1)/2, 1)
X, Y = np.meshgrid(x, y)

exp_x = np.sum(np.multiply(X, Z))
exp_y = np.sum(np.multiply(Y, Z))
print("The expected position is (", exp_x, ", ", exp_y, ")")

X2, Y2 = np.meshgrid(x**2, y**2)
var_x = np.sum(np.multiply(X2, Z))
var_y = np.sum(np.multiply(Y2, Z))
print("The variance is (", var_x, ", ", var_y, ")")
