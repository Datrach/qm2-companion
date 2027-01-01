# Chương 6: phân tử ammonia được đo nhiều lần
import numpy as np
from scipy.constants import e, h, hbar
from scipy.linalg import expm
D = 9.87e-5*e/2; t = h/(4*D); H = np.array([[0, -D], [-D, 0]])
U = lambda t: expm(-1j*H*t/hbar)
print("1. U^+ U = 1:", np.allclose(U(t).conj().T @ U(t), np.eye(2)), "; với np.exp:", np.allclose(np.exp(-1j*H*t/hbar).conj().T @ np.exp(-1j*H*t/hbar), np.eye(2)))
psi = U(t) @ [1, 0]; print(f"2. sau {t*1e12:.1f} ps, xác suất ở bên phải: {abs(psi[1])**2:.6f}")
def do(n):
    p = 1; psi = np.array([1, 0], complex)
    for _ in range(n): psi = U(t/n) @ psi; p *= abs(psi[0])**2; psi = np.array([1, 0], complex)
    return p
for n in (1, 2, 5, 10, 100): print(f"3. n = {n}: {do(n):.4f}, công thức {np.cos(np.pi/2/n)**(2*n):.4f}")
