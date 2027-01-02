"""Bản mới nhất của các hình chương 4, 5, 7, 9, 11 và 13. Chạy: python3 latest_edits.py [tên hàm ...]"""
import sys
from pathlib import Path
TEN_HAM = sys.argv[1:]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
import figure_style; from figure_style import *
GOC = figure_style.RA
import ch04 as ve4, ch05 as ve5
from ch04 import *; from ch05_hydrogen import R
import ch07_angular_momentum as C7
from ch07_angular_momentum import mt, trong
from matplotlib.patches import Rectangle, Circle, Ellipse, Polygon, Wedge
D = GOC/"ch1"; figure_style.RA = D
import inspect
def sua(mod, ten, *thay):
    m = inspect.getsource(getattr(mod, ten))
    for a, b in thay: assert a in m, (ten, a); m = m.replace(a, b)
    exec(m, mod.__dict__); mod.__dict__[ten]()
def gian_rong():
    """Các hình (a), (b), (c) cách xa nhau hơn, chiều cao giữ nguyên, bề rộng không quá 120 mm."""
    sua(ve4, "muc_nang_luong", ("figsize=(104*MM, 42*MM), width_ratios=(1, 1, 1.25)", "figsize=(119*MM, 42*MM), width_ratios=(1, 1, 1.25), gridspec_kw=dict(wspace=.17)"))
    sua(ve4, "truc_giao", ("figsize=(104*MM, 29*MM), sharey=True", "figsize=(119*MM, 29*MM), sharey=True, gridspec_kw=dict(wspace=.22)"))
    sua(ve4, "rao_the", ("figsize=(106*MM, 48*MM)", "figsize=(119*MM, 48*MM), gridspec_kw=dict(wspace=.16)"))
    sua(ve5, "the_hieu_dung", ("figsize=(112*MM, 56*MM)", "figsize=(119*MM, 56*MM)"), ("wspace=.0", "wspace=.16"))
    sua(ve5, "ban_kinh", ('figsize=(110*MM, 76*MM), sharex="row"', 'figsize=(119*MM, 76*MM), sharex="row", gridspec_kw=dict(wspace=.14)'))
def figSGnoitiep():
    C7.luu = lambda f, t, **k: luu(f, t.replace("ch1/", ""), **k)
    sua(C7, "figSGnoitiep", ('fc=XANHN if t == "z" else DON, ec="k", lw=.8', 'fc="none", ec=c, lw=1.9'))
    sua(C7, "figMagMoElec", ('fc="#F1F5F8" if dien else "#FBF1EF", ec=XAM, lw=.9', 'fc="none", ec=XAM, lw=1'))
def figHaiHat():
    """Mật độ xác suất, màu cho biết dấu của hàm sóng, độ đậm cho biết độ lớn."""
    from matplotlib.colors import ListedColormap, BoundaryNorm
    fig, A = plt.subplots(1, 3, figsize=(114*MM, 42*MM), sharey=True, gridspec_kw=dict(wspace=.1)); x = np.linspace(0, 1, 401); X, Y = np.meshgrid(x, x)
    f = lambda n, t: np.sqrt(2)*np.sin(n*np.pi*t); muc = np.array([-5, -4, -3, -2, -1, -.5, .5, 1, 2, 3, 4, 5])
    mau = ["#9E2416", "#B94A3C", "#D07C70", "#E3ABA2", "#F4DAD5", "#FFFFFF", "#DCEAF3", "#AFCFE3", "#7BAFD0", "#40749A", "#0F527F"]; cm, nr = ListedColormap(mau), BoundaryNorm(muc, 11)
    for ax, s, t in zip(A, (0, 1, -1), ("(a) phân biệt được", "(b) boson", "(c) fermion")):
        p = (f(1, X)*f(2, Y)+s*f(1, Y)*f(2, X))/np.sqrt(1+s*s); P = np.sign(p)*p*p; print(t, P.min(), P.max())
        im = ax.contourf(X, Y, P, levels=muc, cmap=cm, norm=nr); ax.contour(X, Y, P, levels=[v for v in muc if v], colors="k", linewidths=.35, linestyles="-")
        ax.plot([0, 1], [0, 1], c="k", lw=.8, ls=(0, (4, 2))); ax.set_aspect("equal"); ax.set_title(t, fontsize=8.5)
        ax.set_xticks([0, .5, 1], ["0", "0,5", "1"]); ax.set_yticks([0, .5, 1], ["0", "0,5", "1"]); ax.set_xlabel("$x_1/a$")
        for q in ax.spines.values(): q.set_visible(True)
    A[0].set_ylabel("$x_2/a$"); cb = fig.colorbar(im, ax=A, shrink=.95, pad=.02, spacing="uniform", ticks=[-5, -3, -1, 1, 3, 5]); cb.ax.set_yticklabels(["5", "3", "1", "1", "3", "5"]); cb.ax.tick_params(labelsize=7.5)
    cb.ax.text(4.6, .77, r"$\psi>0$", transform=cb.ax.transAxes, fontsize=8, va="center", color=XANH); cb.ax.text(4.6, .23, r"$\psi<0$", transform=cb.ax.transAxes, fontsize=8, va="center", color=DO)
    cb.ax.set_title(r"$|\psi|^2a^2$", fontsize=8); luu(fig, "figHaiHat.pdf")
def figPhotonTopo():
    import importlib.util as u
    sp = u.spec_from_file_location("n6ve", Path(__file__).resolve().parent/"ch12_13.py"); m = u.module_from_spec(sp); sp.loader.exec_module(m); figure_style.RA = D
    sua(m, "figPhotonTopo", ('color="#555555", lw=4.6', 'color="#000000", lw=5.2'), ('color="#D5D5D5", lw=3.2', 'color="#FFFFFF", lw=3.4'), ("XANH, 1.5, 9, zorder=z", "DO, 2.1, 11, zorder=z"), ("color=XANH, ha=\"left\", va=\"center\", fontsize=9.5); \n" if False else 'r"$\\mathbf{k}$", color=XANH, ha="left", va="center", fontsize=9.5)', 'r"$\\mathbf{k}$", color=DO, ha="left", va="center", fontsize=10.5)'),
        ('fc="#E6EEF3", ec="k", lw=1, zorder=2', 'fc="#FFFFFF", ec="k", lw=1, zorder=2'), ("fc=DON, ec=\"none\", zorder=2.5", 'fc="#7BAFD0", ec="none", zorder=2.5'), ("color=DO, lw=1.6, zorder=4", "color=XANH, lw=2, zorder=4"), ('XANH, 1.5, 9, zorder=6', 'DO, 2.1, 11, zorder=6'), ('color=XANH, fontsize=9.5, ha="left", va="center", zorder=6', 'color=DO, fontsize=10.5, ha="left", va="center", zorder=6'), ("NAU, 1.2, 8, zorder=5", '"k", 1.5, 9, zorder=5'), ("color=NAU", 'color="k"'), ('color="#8FA5B3"', 'color="#777777"'))
def figBongBong():
    """Bong bóng Einstein: (a) trước khi đo, hàm sóng trải trên mặt cầu r = ct. (b) khi đo, một chấm trên màn."""
    fig, A = plt.subplots(1, 2, figsize=(106*MM, 44*MM), gridspec_kw=dict(wspace=.12)); g = np.radians(np.linspace(-50, 50, 200)); S = 1.5; e = lambda q: np.array([np.cos(np.radians(q)), np.sin(np.radians(q))])
    for k, a in enumerate(A):
        trong(a, (-1.62, 2.35), (-1.56, 1.56)); a.plot(0, 0, "o", color="k", ms=4.5, zorder=5); a.plot(S*np.cos(g), S*np.sin(g), color="k", lw=2.6, solid_capstyle="butt", zorder=4)
        a.text(*(e(-50)*S+[.17, -.08]), "màn", ha="left", va="center", fontsize=8); a.text(0, -.13, "nguồn", ha="center", va="top", fontsize=8); a.set_title(("(a) trước khi đo", "(b) khi đo")[k], fontsize=8.5)
    a, b = A; R = 1.12
    a.add_patch(Circle((0, 0), R, fc="none", ec=XANH, lw=2.4))
    for q in range(0, 360, 45): mt(a, 1.02*R*e(q), (R+.27)*e(q), XANH, 1, 6)
    mt(a, (0, 0), -.985*R*np.array([1, 0]), "k", .8, 7); a.text(-.55, .07, "$r=ct$", ha="center", va="bottom", fontsize=8); a.text(.5, .5, r"$\Psi$", color=XANH, fontsize=10.5, ha="center", va="center")
    t = np.radians(np.linspace(50, 310, 300)); b.plot(S*np.cos(t), S*np.sin(t), color=XAM, lw=1, ls=(0, (2, 3)))
    p = S*e(22); b.plot(*p, "o", color=DO, ms=8, zorder=6); b.text(p[0]+.17, p[1], "photon", color=DO, ha="left", va="center", fontsize=8); b.text(0, .62, "hàm sóng biến mất\nở mọi nơi khác", ha="center", va="center", fontsize=8)
    luu(fig, "figBongBong.pdf")
def lac_():
    import ch04_schrodinger as C4
    C4.luu = lambda f, t, **k: luu(f, t.replace("ch1/", ""), **k)
    sua(C4, "lac", ("figsize=(94*MM, 47*MM)", "figsize=(117*MM, 47*MM)"), ("wspace=.05", "wspace=.17"))
if __name__ == "__main__":
    for f in [globals()[t] for t in TEN_HAM] or (gian_rong, lac_, figSGnoitiep, figHaiHat, figPhotonTopo, figBongBong): f()
