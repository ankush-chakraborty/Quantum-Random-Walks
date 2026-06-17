import numpy as np
import math as m
import matplotlib.pyplot as plt
from qrw import qrwa

n = int(input("Number of steps: "))
k = int(input("Absorbing boundary position: "))
p = 2*n + 3

s1 = np.array([1, 0])
s2 = np.array([0, 1])

e1 = np.outer(s1, s1)
e2 = np.outer(s1, s2)
e3 = np.outer(s2, s1)
e4 = np.outer(s2, s2)

H = 1/m.sqrt(2)*(e1 + e2 + e3 - e4)
coin = 1/m.sqrt(2)*(s1+ 1j*s2)

y = qrwa(coin, H, n, p, k)
x = np.arange((1-p)/2, (p+1)/2, 1)

plt.xlabel("Position")
plt.ylabel("Probability")
plt.plot(x, y)
plt.show()

expectation = np.dot(x, y)
variance = np.dot(x**2, y) - expectation**2
print("The expected position of the particle is ", round(expectation, 2))
print("The variance is ", round(variance, 2))
print("The expected distance from origin is ", round(m.sqrt(variance), 2))
print("Probability of getting absorbed: ", round(y[int((p-3)/2)], 2))
