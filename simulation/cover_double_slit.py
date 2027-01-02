"""Hình bìa sau của sách: vân giao thoa qua hai khe hiện dần khi số điện tử tăng.
Mỗi điện tử để lại một chấm. Vị trí của từng chấm là ngẫu nhiên, chỉ phân bố của rất nhiều chấm là xác định.

Chạy:  python3 cover_double_slit.py
Kết quả là tệp double_slit.png trong thư mục đang mở. Cần numpy, matplotlib."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RATIO = 5.2                                         # khoảng cách hai khe chia cho bề rộng khe
COUNTS = (50, 500, 5000, 50000)


def intensity(u):
    """u là vị trí trên màn chia cho khoảng vân. Giao thoa của hai khe nhân với nhiễu xạ của một khe."""
    return np.cos(np.pi*u)**2*np.sinc(u/RATIO)**2


def detect(number, rng, U=4.5):
    """Lấy mẫu loại trừ: thử một vị trí bất kì và giữ lại với xác suất bằng cường độ."""
    kept = np.empty(0)
    while kept.size < number:
        u = rng.uniform(-U, U, 4*number+100)
        kept = np.concatenate([kept, u[rng.uniform(size=u.size) < intensity(u)]])
    return kept[:number]


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    fig, ax = plt.subplots(2, 4, figsize=(10, 5), height_ratios=(3, 1), sharex=True)
    grid = np.linspace(-4.5, 4.5, 2000)
    curve = intensity(grid)/(intensity(grid).sum()*(grid[1]-grid[0]))
    for k, number in enumerate(COUNTS):
        u = detect(number, rng)
        ax[0, k].set_facecolor("k")
        ax[0, k].scatter(u, rng.uniform(0, 1, number), s=6/number**.25, color="w", lw=0)
        ax[0, k].set(title=f"{number} điện tử", yticks=[], ylim=(0, 1), xlim=(-4.5, 4.5))
        ax[1, k].hist(u, bins=90, range=(-4.5, 4.5), density=True, color="#9CC0D8")
        ax[1, k].plot(grid, curve, color="#B5382A", lw=1)
        ax[1, k].set(yticks=[], xlabel="vị trí / khoảng vân")
    fig.tight_layout()
    fig.savefig("double_slit.png", dpi=200)
    print("double_slit.png")
