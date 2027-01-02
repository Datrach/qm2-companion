# Chương 13: mất kết hợp của một qubit, giải phương trình cho ma trận mật độ chỉ bằng NumPy và SciPy
# d(rho)/dt = (g/2) (sz rho sz - rho). Bản dùng QuTiP cho cùng kết quả: ch13_dephasing_qutip.py
import numpy as np, matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
g = 1.; sz = np.diag([1., -1.]); psi = np.array([1, 1])/2**.5
def dao_ham(t, y): rho = y.reshape(2, 2); return (g/2*(sz @ rho @ sz - rho)).ravel()
t = np.linspace(0, 3, 61)
rho = solve_ivp(dao_ham, (0, 3), np.outer(psi, psi).ravel(), t_eval=t, rtol=1e-9, atol=1e-12).y.T.reshape(-1, 2, 2)
print("t            ", t[::10])
print("|rho01|      ", abs(rho[::10, 0, 1]).round(4)); print("0,5 e^(-g t) ", (.5*np.exp(-g*t[::10])).round(4)); print("rho00        ", rho[::10, 0, 0].round(4))
plt.plot(t, abs(rho[:, 0, 1]), label="$|\\rho_{01}|$"); plt.plot(t, rho[:, 0, 0], label="$\\rho_{00}$")
plt.xlabel("$\\gamma t$"); plt.ylim(0, .6); plt.legend(); plt.savefig("ch13_dephasing.png", dpi=150); plt.show()
