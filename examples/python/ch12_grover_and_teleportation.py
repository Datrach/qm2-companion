import numpy as np
rng = np.random.default_rng(1)
N, w = 8, 5                    # w là câu đúng
s = np.ones(N)/N**.5; psi = s.copy()
O = np.eye(N); O[w, w] = -1    # đổi dấu
D = 2*np.outer(s, s) - np.eye(N)   # đối xứng
# 0.125 0.781 0.945 0.330
for k in range(4): print(k, round(psi[w]**2, 3)); psi = D @ O @ psi
I = np.eye(2); X = I[::-1]; Z = np.diag([1, -1])
H = (X + Z)/2**.5
CN = np.eye(4)[[0, 1, 3, 2]]   # cổng CNOT
a = rng.normal(size=2) + 1j*rng.normal(size=2)
a = a/np.linalg.norm(a)
psi = np.kron(a, [1, 0, 0, 1])/2**.5
psi = np.kron(CN, I) @ psi
psi = np.kron(H, np.eye(4)) @ psi
psi = psi.reshape(4, 2)        # hàng = hai bit
mu = np.linalg.matrix_power
p = lambda m: np.linalg.norm(psi[m])**2
b = lambda m: mu(Z, m//2) @ mu(X, m % 2) @ psi[m]
F = lambda m: abs(np.vdot(a, b(m)))**2/p(m)
for m in range(4): print(m, round(p(m), 3), round(F(m), 3))
