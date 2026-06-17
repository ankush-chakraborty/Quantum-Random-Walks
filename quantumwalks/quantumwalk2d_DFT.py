import numpy as np
import math as m
import matplotlib.pyplot as plt
from qrw import qrw2d

n = int(input("Number of steps: "))
p = 2*n + 3

s1 = np.array([1, 0])
s2 = np.array([0, 1])

f1 = np.kron(s1, s1)
f2 = np.kron(s1, s2)
f3 = np.kron(s2, s1)
f4 = np.kron(s2, s2)

e1 = np.outer(f1, f1)
e2 = np.outer(f1, f2)
e3 = np.outer(f1, f3)
e4 = np.outer(f1, f4)
e5 = np.outer(f2, f1)
e6 = np.outer(f2, f2)
e7 = np.outer(f2, f3)
e8 = np.outer(f2, f4)
e9 = np.outer(f3, f1)
e10 = np.outer(f3, f2)
e11 = np.outer(f3, f3)
e12 = np.outer(f3, f4)
e13 = np.outer(f4, f1)
e14 = np.outer(f4, f2)
e15 = np.outer(f4, f3)
e16 = np.outer(f4, f4)

DFT = 1/2*(e1 + e2 + e3 + e4 + e5 + 1j*e6 - e7 - 1j*e8 + e9 - e10 + e11 - e12 + e13 - 1j*e14 - e15 + 1j*e16)

coin1 = s1
coin2 = s1

Z = qrw2d(coin1, coin2, DFT, n, p)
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
