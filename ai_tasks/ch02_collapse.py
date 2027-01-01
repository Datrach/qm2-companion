# Chương 2: thời gian sụp đổ của nguyên tử hydrogen cổ điển
import numpy as np
from scipy.constants import c, e, epsilon_0 as eps, m_e, pi
from scipy.integrate import solve_ivp
r0 = 5.29177e-11; K = e**2/(4*pi*eps); re = K/(m_e*c**2)
def tau_so(dE_dr, c=c, cuoi=1e-4):
    P = lambda r: 2*K*(K/(m_e*r**2))**2/(3*c**3)             # công thức Larmor với gia tốc hướng tâm
    f = lambda t, r: [-P(r[0])/dE_dr(r[0])]
    het = lambda t, r: r[0] - cuoi*r0
    het.terminal = True
    s = solve_ivp(f, (0, 1), [r0], events=het, rtol=1e-10, atol=1e-22, first_step=1e-16, method="LSODA")
    return s.t[-1], s
dung, s = tau_so(lambda r: K/(2*r**2))     # năng lượng toàn phần E = -K/2r
sai, _ = tau_so(lambda r: K/r**2)          # lỗi: dùng thế năng V = -K/r
print(f"công thức r0^3/(4 re^2 c) = {r0**3/(4*re**2*c):.4e} s")
print(f"giải số, năng lượng toàn phần: {dung:.4e} s; lỗi dùng thế năng: {sai:.4e} s, tỉ số {sai/dung:.4f}")
print("2. c tăng 10 lần thì tau tăng", round(tau_so(lambda r: K/(2*r**2), c=10*c)[0]/dung, 1), "lần, với lỗi:", round(tau_so(lambda r: K/r**2, c=10*c)[0]/sai, 1))
i = len(s.t)//2; print("3. lệch lớn nhất của r^3 so với công thức:", np.max(abs(s.y[0]**3 - (r0**3 - 4*re**2*c*s.t)))/r0**3)
