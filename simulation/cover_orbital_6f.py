"""Hình bìa trước của sách: mặt cắt qua nguyên tử hydrogen ở trạng thái 6f.
Mỗi chấm là một vị trí của điện tử, rút ngẫu nhiên với xác suất tỉ lệ với |psi|^2 trong mặt phẳng xz chứa hạt nhân.
Hai màu ứng với hai dấu của hàm sóng. Đơn vị độ dài là bán kính Bohr.

Chạy:  python3 cover_orbital_6f.py                      (n, l, m = 6, 3, 1 như trên bìa)
       python3 cover_orbital_6f.py --n 4 --l 2 --m 0    (trạng thái khác)
       python3 cover_orbital_6f.py --dots 2000          (ít lần đo hơn)
Kết quả là một tệp PNG trong thư mục đang mở. Cần numpy, scipy, matplotlib."""
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import genlaguerre, lpmv


def psi(n, l, m, x, z):
    """Phần thực của hàm sóng hydrogen trong mặt phẳng xz (y = 0), chưa chuẩn hoá."""
    r = np.hypot(x, z) + 1e-9
    rho = 2*r/n
    radial = np.exp(-rho/2)*rho**l*genlaguerre(n-l-1, 2*l+1)(rho)
    sign = np.where(x < 0, (-1.)**m, 1)            # cos(m phi) với phi = 0 hoặc pi
    return radial*lpmv(m, l, z/r)*sign


def sample(n, l, m, dots, seed):
    """Rút `dots` vị trí theo |psi|^2. Trả về x, z và dấu của hàm sóng."""
    L = 2.5*n*n                                    # nửa cạnh của vùng tính, 90 a0 khi n = 6
    g = np.linspace(-L, L, 1801)
    x, z = np.meshgrid(g, g)
    P = psi(n, l, m, x, z)
    p = (P**2).ravel()
    rng = np.random.default_rng(seed)
    i = rng.choice(p.size, dots, p=p/p.sum())
    h = (g[1]-g[0])/2                              # rải đều trong ô lưới
    return x.ravel()[i]+rng.uniform(-h, h, dots), z.ravel()[i]+rng.uniform(-h, h, dots), P.ravel()[i] > 0


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--n", type=int, default=6)
    a.add_argument("--l", type=int, default=3)
    a.add_argument("--m", type=int, default=1)
    a.add_argument("--dots", type=int, default=60000)
    a.add_argument("--seed", type=int, default=3)
    a = a.parse_args()
    if not (a.n >= 1 and 0 <= a.l < a.n and 0 <= a.m <= a.l):
        raise SystemExit("Cần n >= 1, 0 <= l < n và 0 <= m <= l.")
    x, z, plus = sample(a.n, a.l, a.m, a.dots, a.seed)
    L = 2.2*a.n**2
    fig = plt.figure(figsize=(7, 7), facecolor="#060b10")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor("#060b10")
    size = .9 if a.dots > 20000 else 4
    ax.scatter(x[plus], z[plus], s=size, color="#f38a68", lw=0)
    ax.scatter(x[~plus], z[~plus], s=size, color="#62c4a0", lw=0)
    ax.plot(0, 0, "o", color="w", ms=4)            # hạt nhân, không theo tỉ lệ
    ax.set(xlim=(-L, L), ylim=(-L, L))
    ax.set_aspect("equal")
    ax.set_axis_off()
    name = f"orbital_{a.n}{'spdfghik'[a.l] if a.l < 8 else 'l'+str(a.l)}_m{a.m}.png"
    fig.savefig(name, dpi=250)
    print(name, "|", a.dots, "chấm |", f"khoảng cách trung bình đến hạt nhân trong mặt cắt {np.hypot(x, z).mean():.1f} a0")
