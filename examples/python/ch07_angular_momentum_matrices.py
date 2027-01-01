import numpy as np
m = lambda j: np.arange(j, -j-1, -1)
n = lambda j: m(j)[1:]
Jp = lambda j: np.diag(np.sqrt(j*(j+1) - n(j)*(n(j)+1)), 1)
Jx = lambda j: (Jp(j) + Jp(j).T)/2
Jy = lambda j: (Jp(j) - Jp(j).T)/2j
J = lambda j: (Jx(j), Jy(j), np.diag(m(j)))
dung = lambda x, y, z: np.allclose(x@y - y@x, 1j*z)
for j in (0.5, 1, 1.5, 2): print(j, dung(*J(j)))
A = [np.kron(l, np.eye(2)) for l in J(1)]
B = [np.kron(np.eye(3), s) for s in J(0.5)]
LS = sum(a@b for a, b in zip(A, B))
E = lambda b: np.linalg.eigvalsh(LS + b*(A[2] + 2*B[2]))
print(E(0))
for b in (0, 0.1, 1, 5): print(b, E(b).round(3))
