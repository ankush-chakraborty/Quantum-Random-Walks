import numpy as np
import math as m
import matplotlib.pyplot as plt
from qrw import qrw

n = int(input("Number of steps: "))
p = int(input("Circle size: "))

s1 = np.array([1, 0])
s2 = np.array([0, 1])

e1 = np.outer(s1, s1)
e2 = np.outer(s1, s2)
e3 = np.outer(s2, s1)
e4 = np.outer(s2, s2)

H = 1/m.sqrt(2)*(e1 + e2 + e3 - e4)
coin = (s1+1j*s2)/m.sqrt(2)

y = qrw(coin, H, n, p)
x = np.arange(0, p, 1)

plt.xlabel("Position")
plt.ylabel("Probability")
plt.plot(x, y)
plt.show()

expectation = np.dot(x, y)
variance = np.dot(x**2, y) - expectation**2
print("The expected position of the particle is ", round(expectation, 2))
print("The variance is ", round(variance, 2))
print("The expected distance of the particle from origin is ", round(m.sqrt(variance), 2))

x2 = np.arange(0, p+1, 1)
e = []
v = []

for i in range(p+1):
    x = np.arange(0, p, 1)
    y = qrw(coin, H, i, p)
    exp = np.dot(x, y)
    var = np.dot(x**2, y) - exp**2
    e += [exp,]
    v += [var,]

y2e = np.array(e)
y2v = np.array(v)

plt.xlabel("Number of steps")
plt.ylabel("Expectation")
plt.plot(x2, y2e)
plt.show()

plt.xlabel("Number of steps")
plt.ylabel("Variance")
plt.plot(x2, y2v)
plt.show()
