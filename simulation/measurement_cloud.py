"""Đám mây điện tử là gì? (hình 5.13 của sách)
Chương trình mô phỏng phép đo vị trí của điện tử trong nguyên tử hydrogen. Mỗi lần đo dùng một nguyên tử mới ở cùng một trạng thái và cho một chấm.
Hàng trên là các chấm chiếu lên mặt phẳng xz. Hàng dưới là các vùng chứa 30, 60 và 90 % số lần đo, tính từ |psi|^2.

Chạy:  python3 measurement_cloud.py
       python3 measurement_cloud.py --states 2s 3pz 4dz2 --dots 5000
Kết quả là tệp measurement_cloud.png trong thư mục đang mở. Cần numpy, scipy, matplotlib."""
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import genlaguerre, factorial

q = np.sqrt
# phần góc đã chuẩn hoá, viết theo các cosin chỉ phương x/r, y/r, z/r
ANGULAR = {"s": lambda x, y, z: q(1/4/np.pi)+0*x,
           "px": lambda x, y, z: q(3/4/np.pi)*x, "py": lambda x, y, z: q(3/4/np.pi)*y, "pz": lambda x, y, z: q(3/4/np.pi)*z,
           "dz2": lambda x, y, z: q(5/16/np.pi)*(3*z*z-1), "dzx": lambda x, y, z: q(15/4/np.pi)*z*x,
           "dyz": lambda x, y, z: q(15/4/np.pi)*y*z, "dxy": lambda x, y, z: q(15/4/np.pi)*x*y,
           "dx2y2": lambda x, y, z: q(15/16/np.pi)*(x*x-y*y)}


def radial(n, l, r):
    rho = 2*r/n
    return np.sqrt((2/n)**3*factorial(n-l-1)/(2*n*factorial(n+l)))*np.exp(-rho/2)*rho**l*genlaguerre(n-l-1, 2*l+1)(rho)


def density(n, t, x, y, z):
    r = np.sqrt(x*x+y*y+z*z)+1e-9
    return (radial(n, "spd".index(t[0]), r)*ANGULAR[t](x/r, y/r, z/r))**2


def measure(n, t, dots, rng):
    """Rút bán kính theo r^2 R^2 bằng hàm phân bố tích luỹ, rồi rút hướng theo Y^2 bằng cách loại trừ."""
    r = np.linspace(0, 6*n*n+10, 20001)
    c = np.cumsum(r**2*radial(n, "spd".index(t[0]), r)**2)
    radius = np.interp(rng.uniform(size=dots), c/c[-1], r)
    way = np.empty((0, 3))
    while len(way) < dots:
        v = rng.normal(size=(20*dots, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        w = ANGULAR[t](*v.T)**2
        way = np.vstack([way, v[rng.uniform(0, 1.3, len(v)) < w]])      # 1,3 lớn hơn mọi giá trị của Y^2 ở trên
    return radius[:, None]*way[:dots]


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--states", nargs="+", default=["1s", "2s", "2pz", "3dz2"])
    a.add_argument("--dots", type=int, default=2000)
    a.add_argument("--seed", type=int, default=11)
    a = a.parse_args()
    for s in a.states:
        if not s[0].isdigit() or s[1:] not in ANGULAR or "spd".index(s[1]) >= int(s[0]):
            raise SystemExit(f"Không có trạng thái {s}. Các phần góc có sẵn: {', '.join(ANGULAR)}.")
    rng = np.random.default_rng(a.seed)
    fig, ax = plt.subplots(2, len(a.states), figsize=(2.6*len(a.states), 5.2), squeeze=False)
    for k, s in enumerate(a.states):
        n, t = int(s[0]), s[1:]
        L = {1: 4, 2: 12, 3: 24}.get(n, 2.6*n*n)
        P = measure(n, t, a.dots, rng)
        u = np.linspace(-L, L, 201)
        h = u[1]-u[0]
        y = np.linspace(0, 1.6*L, 161)
        U, V = np.meshgrid(u, u, indexing="ij")
        D = sum((1 if i else .5)*density(n, t, U, v, V) for i, v in enumerate(y))*2*(y[1]-y[0])
        order = np.sort(D.ravel())[::-1]
        c = np.cumsum(order)*h*h
        levels = [order[np.searchsorted(c, p)] for p in (.9, .6, .3)]
        ax[0, k].scatter(P[:, 0], P[:, 2], s=1.2, color="#004878", lw=0)
        ax[1, k].contourf(U, V, D, [*levels, D.max()*1.01], colors=["#D9E6F0", "#9CC0D8", "#004878"])
        for b in ax[:, k]:
            b.set(xlim=(-L, L), ylim=(-L, L), yticks=[])
            b.set_aspect("equal")
        ax[0, k].set_title(s)
        ax[1, k].set_xlabel("$x/a_0$")
        r = np.linalg.norm(P, axis=1)
        l = "spd".index(t[0])
        print(f"{s}: khoảng cách trung bình sau {a.dots} lần đo {r.mean():.2f} a0, lí thuyết {(3*n*n-l*(l+1))/2:.2f} a0, xác suất trong khung hình {D.sum()*h*h:.3f}")
    ax[0, 0].set_ylabel(f"{a.dots} phép đo")
    ax[1, 0].set_ylabel("rất nhiều phép đo")
    fig.tight_layout()
    fig.savefig("measurement_cloud.png", dpi=200)
    print("measurement_cloud.png")
