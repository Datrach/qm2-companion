# Chương 8: Stark, helium và thời gian sống của trạng thái 2p
import numpy as np
from scipy.constants import alpha, c, hbar, e, physical_constants as pc
from scipy.integrate import quad
a0, Eh = pc["Bohr radius"][0], pc["Hartree energy"][0]
R10 = lambda r: 2*np.exp(-r); R20 = lambda r: (2 - r)*np.exp(-r/2)/8**.5; R21 = lambda r: r*np.exp(-r/2)/24**.5
rad = lambda f, g: quad(lambda r: f(r)*g(r)*r**3, 0, 80)[0]
# 1. ma trận của z trong mức n = 2: 2s, 2p0, 2p+1, 2p-1. Phần góc <00|cos|10> = 1/sqrt 3
W = np.zeros((4, 4)); W[0, 1] = W[1, 0] = rad(R20, R21)/3**.5
print("1. trị riêng của z/a0 với n = 2:", np.round(np.linalg.eigvalsh(W), 4))
# bổ chính bậc hai của trạng thái cơ bản: thế phân cực -alpha E^2/2, hệ cơ sở r^k e^{-zeta r} với đối xứng p
n = 10; from math import factorial as f
I = lambda k, a: f(k)/a**(k + 1)
S = np.array([[I(i + j + 2, 2) for j in range(1, n)] for i in range(1, n)])
T = np.array([[.5*(i*j + 2)*I(i + j, 2) - .5*(i + j)*I(i + j + 1, 2) + .5*I(i + j + 2, 2) - I(i + j + 1, 2) for j in range(1, n)] for i in range(1, n)])
v = np.array([2/3**.5*I(i + 3, 2) for i in range(1, n)]); pol = 2*v @ np.linalg.solve(T + .5*S, v)
print(f"2. độ phân cực {pol:.4f} a0^3, E2 = -{pol/2:.4f} E^2 < 0")
Z = 2; ze = np.linspace(1, 2.5, 15001); E = ze**2 - 2*Z*ze + 5/8*ze; i = E.argmin()
print(f"   helium biến phân: zeta = {ze[i]:.4f}, E = {E[i]*Eh/e:.2f} eV (thực nghiệm -79,0 eV)")
# 3. tốc độ phát xạ A = 4 alpha w^3 |r12|^2 / 3c^2
w = 3/8*Eh/hbar; r2 = (rad(R10, R21)*a0)**2/3; A = 4*alpha*w**3*r2/(3*c**2)
print(f"3. thời gian sống của 2p: {1e9/A:.3f} ns; phần góc của 2s-1s: <00|cos|00> = {quad(lambda x: x/2, -1, 1)[0]:.1f} nên tốc độ bằng không")
