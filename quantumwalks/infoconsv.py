import numpy as np
import math as m
import matplotlib.pyplot as plt

n = int(input("Number of steps: "))
p = 2*n + 3

s1 = np.array([1, 0])
s2 = np.array([0, 1])
coin = s1

e1 = np.outer(s1, s1)
e2 = np.outer(s1, s2)
e3 = np.outer(s2, s1)
e4 = np.outer(s2, s2)

move_r = np.roll(np.eye(p), 1, axis = 0)
move_l = np.roll(np.eye(p), -1, axis = 0)

H = 1/m.sqrt(2)*(e1 + e2 + e3 - e4)
I_p = np.eye(p)
I_c = np.eye(2)
S = np.kron(e1, move_r) + np.kron(e4, move_l)

U = np.dot(S, np.kron(H, I_p))

posn_i = np.zeros(p)
posn_i[int((p-1)/2)] = 1
psi_i = np.kron(coin, posn_i)

psi_f = psi_i
for i in range(n):
    psi_f = np.dot(U, psi_f)

prob = []
for i in range(p):
    posn = np.zeros(p)
    posn[i] = 1
    m = np.kron(I_c, np.outer(posn, posn))
    a = np.matmul(m, psi_f)
    prob += [np.inner(np.conjugate(a), a).real,]

y1 = np.array(prob)
x1 = np.arange((1-p)/2, (p+1)/2, 1)

plt.xlabel("Position")
plt.ylabel("Probability")
plt.plot(x1, y1)
plt.show()

k = int(input("Enter number of steps to retrace: "))

S_inv = np.kron(e1, move_l) + np.kron(e4, move_r)
U_inv = np.dot(np.kron(H, I_p), S_inv)

psi_r = psi_f
for i in range(k):
    psi_r = np.dot(U_inv, psi_r)

prob = []
for i in range(p):
    posn = np.zeros(p)
    posn[i] = 1
    m = np.kron(I_c, np.outer(posn, posn))
    a = np.matmul(m, psi_r)
    prob += [np.inner(np.conjugate(a), a).real**2,]

y2 = np.array(prob)
x2 = np.arange((1-p)/2, (p+1)/2, 1)

plt.xlabel("Position")
plt.ylabel("Probability")
plt.plot(x2, y2)
plt.show()

psi_r = psi_f
for i in range(n):
    psi_r = np.dot(U_inv, psi_r)

error = abs(psi_i - psi_r)
check = []
for i in error:
    if i >= 10**(-13):
        check += [False,]
    else:
        check += [True,]

if np.array(check).all():
    print("The initial state has been recovered on full retracement and information is conserved.")
else:
    print("The initial state has not been recoveredand information is not conserved.")
