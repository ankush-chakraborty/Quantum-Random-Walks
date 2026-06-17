def qrw(coin, C, n, p):
    import numpy as np
    import math as m

    s1 = np.array([1, 0])
    s2 = np.array([0, 1])
    
    e1 = np.outer(s1, s1)
    e2 = np.outer(s1, s2)
    e3 = np.outer(s2, s1)
    e4 = np.outer(s2, s2)

    move_r = np.roll(np.eye(p), 1, axis = 0)
    move_l = np.roll(np.eye(p), -1, axis = 0)
    
    I_p = np.eye(p)
    I_c = np.eye(2)
    S = np.kron(e1, move_r) + np.kron(e4, move_l)

    U = np.dot(S, np.kron(C, I_p))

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
        
    return np.array(prob)

def qrwa(coin, C, n, p, k):
    import numpy as np
    import math as m

    s1 = np.array([1, 0])
    s2 = np.array([0, 1])
    
    e1 = np.outer(s1, s1)
    e2 = np.outer(s1, s2)
    e3 = np.outer(s2, s1)
    e4 = np.outer(s2, s2)

    move_r = np.roll(np.eye(p), 1, axis = 0)
    move_r[int(k+(p+1)/2), int(k+(p-1)/2)] = 0
    move_r[int(k+(p-1)/2), int(k+(p-1)/2)] = 1
    move_l = np.roll(np.eye(p), -1, axis = 0)
    move_l[int(k+(p-3)/2), int(k+(p-1)/2)] = 0
    move_l[int(k+(p-1)/2), int(k+(p-1)/2)] = 1
    
    I_p = np.eye(p)
    I_c = np.eye(2)
    S = np.kron(e1, move_r) + np.kron(e4, move_l)
        
    U = np.dot(S, np.kron(C, I_p))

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
        
    return np.array(prob)

def qrw2d(coin1, coin2, C, n, p):
    import numpy as np
    import math as m

    s1 = np.array([1, 0])
    s2 = np.array([0, 1])

    s11 = np.kron(s1, s1)
    s12 = np.kron(s1, s2)
    s21 = np.kron(s2, s1)
    s22 = np.kron(s2, s2)
    
    e1 = np.outer(s11, s11)
    e2 = np.outer(s11, s12)
    e3 = np.outer(s11, s21)
    e4 = np.outer(s11, s22)
    e5 = np.outer(s12, s11)
    e6 = np.outer(s12, s12)
    e7 = np.outer(s12, s21)
    e8 = np.outer(s12, s22)
    e9 = np.outer(s21, s11)
    e10 = np.outer(s21, s12)
    e11 = np.outer(s21, s21)
    e12 = np.outer(s21, s22)
    e13 = np.outer(s22, s11)
    e14 = np.outer(s22, s12)
    e15 = np.outer(s22, s21)
    e16 = np.outer(s22, s22)

    move_r = np.roll(np.eye(p), 1, axis = 0)
    move_l = np.roll(np.eye(p), -1, axis = 0)

    move_rr = np.kron(move_r, move_r)
    move_rl = np.kron(move_r, move_l)
    move_lr = np.kron(move_l, move_r)
    move_ll = np.kron(move_l, move_l)
    
    I_p = np.eye(p**2)
    I_c = np.eye(4)
    S = np.kron(e1, move_rr) + np.kron(e6, move_rl) + np.kron(e11, move_lr) + np.kron(e16, move_ll)

    U = np.dot(S, np.kron(C, I_p))

    posn1_i = np.zeros(p)
    posn2_i = np.zeros(p)
    posn1_i[int((p-1)/2)] = 1
    posn2_i[int((p-1)/2)] = 1
    posn2d_i = np.kron(posn1_i, posn2_i)
    dcoin = np.kron(coin1, coin2)
    psi_i = np.kron(dcoin, posn2d_i)

    psi_f = psi_i
    for i in range(n):
        psi_f = np.dot(U, psi_f)
    
    prob = []
    for i in range(p):
        l = []
        for j in range(p):
            posn1 = np.zeros(p)
            posn2 = np.zeros(p)
            posn1[i] = 1
            posn2[j] = 1
            posn = np.kron(posn1, posn2)
            m = np.kron(I_c, np.outer(posn, posn))
            a = np.matmul(m, psi_f)
            l += [np.inner(np.conjugate(a), a).real,]
        prob += [l,]

    return np.array(prob)
