# Chương 1: ba công thức bức xạ vật đen ở T = 5772 K và ba điểm tự kiểm tra
import numpy as np, matplotlib.pyplot as plt
from scipy.constants import h, c, k, sigma
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
T = 5772.
planck = lambda l: 2*np.pi*h*c**2/l**5/np.expm1(np.minimum(h*c/(l*k*T), 700))
rayleigh = lambda l: 2*np.pi*c*k*T/l**4
a, b = 2*np.pi*h*c**2, h*c/(k*T)      # a, b chọn để công thức Wien trùng với Planck khi bước sóng ngắn
wien = lambda l: a*l**-5*np.exp(-b/l)
per_nu = lambda nu: 2*np.pi*h*nu**3/c**2/np.expm1(h*nu/(k*T))
tich_phan = quad(planck, 5e-8, 2e-6, limit=500)[0] + quad(planck, 2e-6, 1e-2, limit=500)[0]
l_max = minimize_scalar(lambda l: -planck(l), bounds=(2e-7, 2e-6), method="bounded", options={"xatol": 1e-13}).x
nu_max = minimize_scalar(lambda nu: -per_nu(nu), bounds=(1e14, 1e15), method="bounded").x
print(f"1. cực đại {planck(l_max)*1e-9/1e3:.1f} kW/m2/nm, chia cho pi được {planck(l_max)*1e-9/1e3/np.pi:.1f} kW/m2/nm/sr")
print(f"2. diện tích / (sigma T^4) = {tich_phan/(sigma*T**4):.6f}")
print(f"3. cực đại theo bước sóng {l_max*1e9:.1f} nm, cực đại theo tần số ứng với {c/nu_max*1e9:.1f} nm")
print(f"   Rayleigh-Jeans / Planck tại 10 um: {rayleigh(1e-5)/planck(1e-5):.3f}, Wien / Planck tại 0,3 um: {wien(3e-7)/planck(3e-7):.5f}")
l = np.linspace(1e-7, 3e-6, 800)
for f, ten in ((planck, "Planck"), (wien, "Wien"), (rayleigh, "Rayleigh-Jeans")): plt.plot(l*1e9, f(l)*1e-12, label=ten)
plt.ylim(0, 130); plt.xlabel("bước sóng (nm)"); plt.ylabel("kW/(m² nm)"); plt.legend(); plt.savefig("ch01_planck.png", dpi=150); plt.show()
