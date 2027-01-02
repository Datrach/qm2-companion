"""Hình 13.2 của sách: quỹ đạo của điện tử sau hai khe theo cơ học Bohm.

Quỹ đạo không được vẽ phỏng theo mà được tính bằng cách giải phương trình sóng dẫn hướng (13.4)

    dx/dt = (hbar/m) Im[ (dpsi/dx)/psi ],

với psi là tổng của hai bó sóng Gauss, là nghiệm chính xác của phương trình Schrödinger tự do.
Đơn vị: độ rộng ban đầu của mỗi bó sóng sigma = 1, hbar = m = 1. Hai khe ở x = +SLIT và x = -SLIT.
Chuyển động dọc theo trục từ khe đến màn là đều, nên thời gian t cũng cho biết khoảng cách từ hai khe.

Chương trình còn kiểm tra hai tính chất nêu trong sách:
1. Không quỹ đạo nào vượt qua trục đối xứng x = 0, và các quỹ đạo không cắt nhau.
2. Nếu vị trí ban đầu phân bố theo |psi|^2 thì vị trí trên màn cũng phân bố theo |psi|^2,
   nên cơ học Bohm cho cùng các vân giao thoa với cơ học lượng tử thông thường.

Chạy:  python3 bohm_two_slits.py            vẽ hình, kết quả là tệp bohm_two_slits.png
       python3 bohm_two_slits.py --paths 60   đổi số quỹ đạo qua mỗi khe
Chạy được trên trang Python trực tuyến, xem README.md. Cần numpy, scipy, matplotlib."""
import argparse
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.stats import norm

SLIT = 6.0          # nửa khoảng cách giữa hai khe, tính theo sigma
T_SCREEN = 14.0     # thời điểm đến màn


def packets(x, t):
    """Hai bó sóng Gauss và độ rộng phức w của chúng. Thừa số chung phụ thuộc t không ảnh hưởng đến vận tốc."""
    w = 1+0.5j*t
    return np.exp(-(x-SLIT)**2/(4*w)), np.exp(-(x+SLIT)**2/(4*w)), w


def density(x, t):
    """|psi|^2, chuẩn hoá trên lưới x."""
    a, b, _ = packets(x, t)
    p = abs(a+b)**2
    return p/(p.sum()*(x[1]-x[0]))


def velocity(t, x):
    """Phương trình sóng dẫn hướng: v = Im(psi'/psi)."""
    a, b, w = packets(x, t)
    return np.imag(-((x-SLIT)*a+(x+SLIT)*b)/(2*w)/(a+b))


def trajectories(x0, times, tol=1e-8):
    return solve_ivp(velocity, (0, times[-1]), x0, t_eval=times, rtol=tol, atol=tol/100).y


def start_points(number):
    """Các điểm xuất phát cách đều theo xác suất trong mỗi khe."""
    q = norm.ppf((np.arange(number)+0.5)/number)
    return np.sort(np.concatenate([SLIT+q, -SLIT+q]))


def check():
    x0 = start_points(1000)
    y = trajectories(x0, np.linspace(0, T_SCREEN, 60), 1e-7)
    print("không quỹ đạo nào qua trục đối xứng:", bool(np.all(np.sign(y) == np.sign(x0)[:, None])))
    print("các quỹ đạo không cắt nhau:         ", bool(np.all(np.diff(y, axis=0) > 0)))
    grid = np.linspace(-60, 60, 24001)
    cdf = np.cumsum(density(grid, T_SCREEN))*(grid[1]-grid[0])
    gap = np.max(abs(np.interp(y[:, -1], grid, cdf)-(np.arange(x0.size)+0.5)/x0.size))
    print(f"sai khác lớn nhất giữa phân bố trên màn và |psi|^2: {gap:.4f}")
    return gap


def draw(number, name="bohm_two_slits.png"):
    times = np.linspace(0, T_SCREEN, 500)
    x0 = start_points(number)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7, 4), sharey=True, gridspec_kw=dict(width_ratios=[4.2, 1], wspace=0.02))
    for start, path in zip(x0, trajectories(x0, times)):
        a.plot(times, path, color="#004878" if start > 0 else "#B5382A", lw=0.7)
    for low, high in ((-18, -SLIT-1.9), (-SLIT+1.9, SLIT-1.9), (SLIT+1.9, 18)):
        a.plot([0, 0], [low, high], color="k", lw=3)
    a.axhline(0, color="k", lw=0.8)
    a.set(xlim=(-0.25, T_SCREEN), ylim=(-18, 18), xticks=[], yticks=[], xlabel="khoảng cách từ hai khe", ylabel="vị trí")
    grid = np.linspace(-18, 18, 800)
    b.fill_betweenx(grid, 0, density(grid, T_SCREEN), color="#BFD6E6")
    b.plot(density(grid, T_SCREEN), grid, color="k", lw=1)
    b.set(xticks=[], xlabel=r"$|\psi|^2$ trên màn")
    fig.savefig(name, dpi=200, bbox_inches="tight")
    print(name)
    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quỹ đạo Bohm sau hai khe")
    parser.add_argument("--paths", type=int, default=22, help="số quỹ đạo qua mỗi khe (trong sách: 22)")
    check()
    draw(parser.parse_known_args()[0].paths)
