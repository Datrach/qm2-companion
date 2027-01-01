"""Hình nền cho bốn trang mở đầu các phần, khổ 160 x 128 mm. Mỗi chấm đều được tính, không phải chấm trang trí.
I: điện tử đến màn sau hai khe. II: mặt cầu Bloch và hình chiếu của vector trạng thái. III: bảng tuần hoàn, nguyên tố Z có Z chấm. IV: hai hạt vướng lượng tử.
Chạy: python3 part_pages.py [tên hàm...]"""
import sys
from figure_style import *
W, H = 160, 128
def nen():
    fig = plt.figure(figsize=(W/25.4, H/25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off"); return fig, ax
def cham(ax, x, y, d, m, z=2):
    """Chấm tròn đường kính d (mm), tô kín, không viền."""
    ax.scatter(x, y, s=(np.asarray(d)*72/25.4)**2, c=m, lw=0, zorder=z)
def ghi(fig, t): fig.savefig(RA/"ch1"/t); plt.close(fig); print(t)
def figPhan1():
    """Phân bố cos^2 nhân sinc^2, số chấm tăng dần từ trên xuống như ảnh chụp của Tonomura theo thời gian."""
    r = np.random.default_rng(3); fig, ax = nen(); N = 60000
    x = r.uniform(-1, 1, N); y = H*(1-np.sqrt(r.uniform(0, 1, N))); P = np.cos(np.pi*x*4.5)**2*np.sinc(x*1.02)**2
    g = (r.uniform(0, 1, N) < P) & (r.uniform(0, 1, N) < (.03+.97*(1-y/H)**1.6)); x, y = x[g], y[g]; k = r.uniform(0, 1, len(x)) < .09
    cham(ax, W/2+x[~k]*W/2, y[~k], .62, XANH); cham(ax, W/2+x[k]*W/2, y[k], .8, DO, 3); print(len(x)); ghi(fig, "figPhan1.pdf")
def cau(N):
    i = np.arange(N)+.5; z = 1-2*i/N; f = np.pi*(1+5**.5)*i; s = np.sqrt(1-z*z); return np.c_[s*np.cos(f), s*np.sin(f), z]
def nghieng(P, a=.38, b=.5):
    P = P@np.array([[np.cos(b), -np.sin(b), 0], [np.sin(b), np.cos(b), 0], [0, 0, 1]]).T; return np.c_[P[:, 0], P[:, 2]*np.cos(a)+P[:, 1]*np.sin(a), P[:, 2]*np.sin(a)-P[:, 1]*np.cos(a)]
def figPhan2():
    fig, ax = nen(); R, c = 50, np.array([W/2, 63]); th, ph = np.radians(52), np.radians(-35); v = np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
    P = cau(2600); q = nghieng(P); p = (1+P@v)/2      # xác suất tìm thấy trạng thái tại điểm P của mặt cầu
    s = q[:, 2] > 0; cham(ax, *(c+R*q[~s, :2]).T, .42, "#9CB8CC", 1); cham(ax, *(c+R*q[s, :2]).T, .35+1.25*p[s]**2, XANH, 2)
    T = lambda A: c+R*nghieng(np.atleast_2d(np.array(A, float)))[:, :2]; t = np.linspace(0, 2*np.pi, 90)
    a = T(v)[0]; b = T([0, 0, v[2]])[0]; z = T([[0, 0, -1.13], [0, 0, 1.17]]); ax.plot(*z.T, c="k", lw=.8, zorder=4)
    ax.annotate("", a, c, arrowprops=dict(arrowstyle="-|>", lw=2.2, color=DO, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=6); ax.plot(*np.array([a, b]).T, c=DO, lw=1, ls=(0, (3, 2.5)), zorder=5); ax.plot(*np.array([c, b]).T, c=DO, lw=3.2, solid_capstyle="butt", zorder=5)
    cham(ax, [c[0], b[0]], [c[1], b[1]], 1.9, "k", 7); ax.text(z[1, 0], z[1, 1]+1.5, r"$|0\rangle$", ha="center", va="bottom", fontsize=12); ax.text(z[0, 0], z[0, 1]-1.5, r"$|1\rangle$", ha="center", va="top", fontsize=12); ax.text(a[0]+7, a[1]+3, r"$|\psi\rangle$", color=DO, fontsize=13, zorder=7); ghi(fig, "figPhan2.pdf")
def figPhan3():
    r = np.random.default_rng(5); fig, ax = nen(); o = 8.1; x0 = (W-18*o)/2+o/2; y0 = H-20
    def vt(Z):
        for k, (a, n) in enumerate(((1, 2), (3, 8), (11, 8), (19, 18), (37, 18), (55, 32), (87, 32))):
            if a <= Z < a+n: break
        i = Z-a
        if n == 2: return k, (0 if i == 0 else 17), "s"
        if i < 2: return k, i, "s"
        if n-i <= 6: return k, 18-(n-i), "p"
        if n == 32 and i < 17: return k+2.6, i+1, "f"       # La đến Lu và Ac đến Lr ở hai hàng dưới
        return k, i-(n-18), "d"
    for Z in range(1, 119):
        h, c, l = vt(Z); k = np.arange(Z)+.5; q = .5*o*.86*np.sqrt(k/Z)*(.42+.58*(Z/118)**.33); f = k*np.pi*(3-5**.5)+r.uniform(0, 6.28)
        cham(ax, x0+c*o+q*np.cos(f), y0-h*o+q*np.sin(f), .5, {"s": DO, "p": XANH, "d": "#7A7A7A", "f": "k"}[l])
    ghi(fig, "figPhan3.pdf")
def figPhan4():
    r = np.random.default_rng(8); fig, ax = nen(); R = 32; P = cau(1100); q = nghieng(P, .3, .2); s = q[:, 2] > -.15; m = r.integers(0, 2, len(P)); A, B = np.array([40, 64]), np.array([120, 64])
    d = .55+.75*np.clip(q[:, 2], 0, 1)
    for C, g, k in ((A, m, 1), (B, 1-m, -1)):      # điểm ở bên phải là ảnh gương của điểm bên trái và luôn cho kết quả ngược lại
        for u, c in ((0, XANH), (1, DO)): w = s & (g == u); cham(ax, C[0]+k*R*q[w, 0], C[1]+R*q[w, 1], d[w], c)
    for i in r.choice(np.nonzero(q[:, 2] > .05)[0], 46, replace=False):
        a, b = A+R*q[i, :2], B+R*q[i, :2]*[-1, 1]; t = np.linspace(0, 1, 60); z = (q[i, 1])*16*np.sin(np.pi*t); ax.plot(a[0]+(b[0]-a[0])*t, a[1]+z, c="#B8B8B8", lw=.35, zorder=1)
    ghi(fig, "figPhan4.pdf")
if __name__ == "__main__":
    for t in sys.argv[1:] or ["figPhan1", "figPhan2", "figPhan3", "figPhan4"]: globals()[t]()
