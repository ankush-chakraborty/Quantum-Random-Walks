import numpy as np
import math as m
import matplotlib.pyplot as plt
from qrw import qrw
import matplotlib.animation as animation
from IPython import display

fig = plt.figure()

axis = plt.axes(xlim = (-101, 101), ylim = (0, 1))
plt.xlabel("Position")
plt.ylabel("Probability")
line, = axis.plot([], [], lw = 3)

def init():
    line.set_data([], [])
    return line,

def animate(n):
    p = 2*n + 3
    s1 = np.array([1, 0])
    s2 = np.array([0, 1])

    e1 = np.outer(s1, s1)
    e2 = np.outer(s1, s2)
    e3 = np.outer(s2, s1)
    e4 = np.outer(s2, s2)

    H = 1/m.sqrt(2)*(e1 + e2 + e3 - e4)
    coin = s1
    
    y = qrw(coin, H, n, p)
    x = np.arange((1-p)/2, (p+1)/2, 1)
    line.set_data(x, y)

    return line,

anim = animation.FuncAnimation(fig, animate, init_func = init, frames = 200, interval = 40, blit = True)
anim.save("vid.gif", writer="pillow")
plt.show()

