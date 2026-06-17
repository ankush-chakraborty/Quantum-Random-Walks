import numpy as np
import math as m
import cmath as c
import matplotlib.pyplot as plt

n = int(input("Number of steps: "))
l = float(input("Noise parameter: "))

p = 2*n + 3
f = m.sqrt(1-l**2)

s1 = np.array([1, 0])
s2 = np.array([0, 1])
coin = s2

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
S_conj = np.kron(e1, move_l) + np.kron(e4, move_r)

U = np.dot(S, np.kron(H, I_p))
U_conj = np.dot(np.kron(H, I_p), S_conj)

posn_i = np.zeros(p, dtype = np.complex_)
posn_i[int((p-1)/2)] = 1 + 0j
psi_i = np.kron(coin, posn_i)
rho_i = np.outer(psi_i, np.conjugate(psi_i))

rho_f = rho_i
for i in range(n):
    rho_f = np.dot(np.dot(U, rho_f), U_conj)
    
    for j in range(2*p):
        for k in range(2*p):
            s = ((j >= p) and (k <= p)) or ((j <= p) and (k >= p))
            if s:
                rho_f[j, k] = f*rho_f[j, k]

prob = []
for i in range(p):
    posn = np.zeros(p)
    posn[i] = 1
    m_o = np.kron(I_c, np.outer(posn, posn))
    a = np.dot(np.dot(m_o, rho_f), m_o)
    prob += [abs(np.trace(a)),]

y = np.array(prob)
x = np.arange((1-p)/2, (p+1)/2, 1)

plt.xlabel("Position")
plt.ylabel("Probability")
plt.plot(x, y)
plt.show()

exp = np.dot(x, y)
var = np.dot(x**2, y) - exp**2
print("The expected position of the particle is ", round(exp, 2))
print("The variance is ", round(var, 2))
print("The expected distance from origin is ", round(m.sqrt(var), 2))
