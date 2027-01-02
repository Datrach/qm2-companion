# Chương 9: Hartree-Fock cho helium chỉ bằng NumPy và SciPy, bộ cơ sở là các hàm Gauss dạng s có số mũ theo cấp số nhân
# Bản dùng PySCF, tính được cả nguyên tử nitơ: ch09_helium_pyscf.py
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
def helium(a, Z=2):                                                         # a là các số mũ của hàm Gauss
    n = len(a)
    N = (2*a/np.pi)**.75; NN = np.outer(N, N); p = a[:, None] + a[None, :]
    S = NN*(np.pi/p)**1.5                                                   # ma trận phủ sóng
    T = NN*3*np.outer(a, a)/p*(np.pi/p)**1.5                                # động năng
    V = -NN*2*np.pi*Z/p                                                     # lực hút của hạt nhân
    P, Q = p[:, :, None, None], p[None, None, :, :]
    J = NN[:, :, None, None]*NN[None, None]*2*np.pi**2.5/(P*Q*np.sqrt(P + Q))   # lực đẩy giữa hai điện tử
    H = T + V; D = np.zeros((n, n)); cu = 1
    for vong in range(200):                                                 # thủ tục tự hợp
        G = np.einsum("rs,pqrs->pq", D, J) - np.einsum("rs,psrq->pq", D, J)/2
        E = np.sum(D*(2*H + G))/2; e, C = eigh(H + G, S); D = 2*np.outer(C[:, 0], C[:, 0])
        if abs(E - cu) < 1e-11: break
        cu = E
    K = np.sum(D*T); return E, e[0], (E - K)/K
for n in (1, 2, 3, 4, 6, 8):
    so_mu = lambda x: np.exp(x[0] + x[1]**2*np.arange(n))                   # số mũ nhỏ nhất và tỉ số giữa hai số mũ liền nhau
    x = minimize(lambda x: helium(so_mu(x))[0], [-1.5, 1.1], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-7)).x   # nguyên lí biến phân
    E, eps, ti_so = helium(so_mu(x)); print(f"{n} hàm Gauss: E = {E:.5f} Hartree = {27.2114*E:.2f} eV, eps = {eps:.4f}, V/K = {ti_so:.4f}")
print("giới hạn Hartree-Fock: -2.86168 Hartree, thực nghiệm: -2.9037 Hartree")
