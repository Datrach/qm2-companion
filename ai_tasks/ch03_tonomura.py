# Chương 3: lấy mẫu từng điện tử theo phân bố giao thoa
import numpy as np, matplotlib.pyplot as plt
rng = np.random.default_rng(0)
D, L, w = 1.0, 6.0, 2.0                       # khoảng vân, nửa bề rộng màn, độ rộng đường bao (đơn vị khoảng vân)
y = np.linspace(-L, L, 20001); dy = y[1] - y[0]
song = lambda s: np.exp(-y**2/(4*w**2) + 1j*s*np.pi*y/D)/2**.5   # sóng từ khe trên (s = 1) và khe dưới (s = -1)
def phan_bo(khe):
    p = abs(sum(song(s) for s in khe))**2
    return p/(p.sum()*dy)
def mau(p, n):                                # mỗi điện tử một số ngẫu nhiên độc lập
    F = np.cumsum(p)*dy
    return np.interp(rng.random(n), F, y)
hai, mot = phan_bo([1, -1]), phan_bo([1])
cuong_do = (phan_bo([1]) + phan_bo([-1]))/2   # lỗi: cộng cường độ
print("1. tổng xác suất:", round(hai.sum()*dy, 6))
def C(v): return (2/len(v))**.5*np.cos(2*np.pi*v/D).sum()
for ten, p in (("hai khe", hai), ("một khe", mot), ("cộng cường độ", cuong_do)): print("2.", ten, "C =", [round(C(mau(p, n)), 1) for n in (10, 100, 1000, 10000)])
v = mau(hai, 200000); print("3. tương quan giữa hai điện tử liên tiếp:", round(np.corrcoef(v[:-1], v[1:])[0, 1], 4))
fig, ax = plt.subplots(1, 4, figsize=(10, 2.6), sharey=True)
for a, n in zip(ax, (10, 100, 1000, 10000)): a.plot(mau(hai, n), rng.random(n), "k.", ms=1.5 if n < 5000 else .5); a.set_title(n); a.set_yticks([])
fig.savefig("ch03_tonomura.png", dpi=150); plt.show()
