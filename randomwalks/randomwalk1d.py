import random as r
import numpy as np
import math
import matplotlib.pyplot as plt

N = int(input("Enter number of steps"))
t = int(input("Enter number of trials"))
l = []

a = 2*np.random.randint(2, size = N)-1
s = []
d = 0

for i in a:
    d += i
    s += [d,]

x = np.arange(1, N+1, 1)
y = np.array(s)
plt.xlabel("Time")
plt.ylabel("Position")
plt.plot(x, y)
plt.show()


for i in range(t):
    k = 2*np.random.randint(2, size = N)-1
    l += [sum(k),]

m = list(None for i in range(-N, N+1))
for j in range(-N, N+1):
    count = 0
    for i in l:
        if i == j:
            count += 1
    m[N+j] = count/t

x_avg = 1/t*sum(l)
x_rms = math.sqrt(1/t*sum(i**2 for i in l))


x = np.arange(-N, N+1, 1)
y = np.array(m)
plt.xlabel("Final distance")
plt.ylabel("Probability")
plt.plot(x, y)
plt.show()

print("The average displacement is ", x_avg)
print("The root mean squared distance is ", x_rms)

b = []
for i in range(51):
    for i in range(t):
        k = 2*np.random.randint(2, size = i)-1
        l += [sum(k),]

    x_avg = 1/t*sum(l)
    var = 1/t*sum(i**2 for i in l) - x_avg**2
    b += [var,]

x = np.arange(-50, 50+1, 1)
y = np.array(b)
plt.xlabel("Number of steps")
plt.ylabel("Variance")
plt.plot(x, y)
plt.show()

