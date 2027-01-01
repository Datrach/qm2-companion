import numpy as np
rng = np.random.default_rng(1)
z = np.diag([1., -1.]); x = np.array([[0, 1.], [1, 0]])
P = lambda t: np.cos(2*t)*z + np.sin(2*t)*x
psi = np.array([1, 0, 0, 1])/2**.5
# lượng tử
E = lambda a, b: psi @ np.kron(P(a), P(b)) @ psi
# biến số ẩn
lam = rng.uniform(0, np.pi, 10**6)
f = lambda t: np.sign(np.cos(2*(lam - t)))
E_an = lambda a, b: np.mean(f(a)*f(b))
a, b, a1, b1 = np.radians([0, 22.5, 45, 67.5])
S = lambda F: F(a, b) - F(a, b1) + F(a1, b) + F(a1, b1)
print(S(E), S(E_an))             # 2.83 và 2.00
goc = 0.3    # góc quay của mỗi hạt môi trường (rad)
n = np.array([0, 10, 50, 100])
print(0.5*np.cos(goc)**n)        # 0.5 0.317 0.051 0.005
