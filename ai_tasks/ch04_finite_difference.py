# Chương 4: phương trình Schrodinger một chiều bằng hiệu hữu hạn
import numpy as np
from scipy.constants import hbar, m_e, e
from scipy.linalg import eigh_tridiagonal
t = hbar**2/(2*m_e*(1e-9)**2)/e                # eV nm^2
def muc(V, a, b, n=1000, k=6):
    x = np.linspace(a, b, n + 2)[1:-1]; d = x[1] - x[0]
    return x, *eigh_tridiagonal(2*t/d**2 + V(x), -t/d**2*np.ones(n - 1), select="i", select_range=(0, k - 1))
x, E, psi = muc(lambda x: 0*x, 0, 1)
print("1. hố vô hạn 1 nm:", np.round(E[:3], 4), "eV")
L = 1.; V0 = 20*t/(L/2)**2                     # A^2 = 2m V0 (L/2)^2 / hbar^2 = 20
ho = lambda x: np.where(abs(x) < L/2, 0, V0)
for hop in (3, 6):
    _, E, psi = muc(ho, -hop/2, hop/2, k=8); print(f"2. A^2 = 20, V0 = {V0:.3f} eV, hộp {hop} nm: {np.sum(E < V0)} mức liên kết, xi =", np.round(np.sqrt(E[E < V0]/t)*L/2, 3), ", các mức trên V0:", np.round(E[E > V0][:3], 2))
nut = [int(np.sum(np.diff(np.sign(p[abs(p) > 1e-6])) != 0)) for p in psi.T[:3]]
print("3. số điểm nút:", nut, ", 2000 điểm:", np.round(np.sqrt(muc(ho, -3, 3, n=2000)[1][:3]/t)*L/2, 3))
_, E, _ = muc(lambda x: .5*x**2*4*t, -6, 6, n=2000); print("   thử với dao động tử, E/E1 =", np.round(E/E[0], 3))
