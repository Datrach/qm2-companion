"""Các hình của chương 5 (nguyên tử hydrogen). Chạy: python3 ch05_hydrogen.py [tên hàm ...]
Đơn vị nguyên tử: độ dài a0, năng lượng rydberg khi có ghi."""
import sys
from figure_style import *
from scipy.special import genlaguerre, factorial, lpmv
from scipy.optimize import brentq
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
MM = 1/25.4                       # các cỡ hình dưới đây ghi theo milimet, thu nhỏ theo bảng của hội đồng 12/2026
pi = np.pi; mui = dict(arrowstyle="-|>", color="k", lw=.8, shrinkA=0, shrinkB=0, mutation_scale=8)

def R(n, l, r, Z=1):
    N = np.sqrt((2*Z/n)**3*factorial(n-l-1)/(2*n*factorial(n+l))); x = 2*Z*r/n
    return N*np.exp(-x/2)*x**l*genlaguerre(n-l-1, 2*l+1)(x)
# hàm điều hoà cầu thực theo toạ độ Descartes, đã chuẩn hoá (r bất kì, chia r^l)
q = np.sqrt
Y = {"s": lambda x, y, z, r: 0*x+q(1/4/pi), "px": lambda x, y, z, r: q(3/4/pi)*x/r, "py": lambda x, y, z, r: q(3/4/pi)*y/r, "pz": lambda x, y, z, r: q(3/4/pi)*z/r,
     "dz2": lambda x, y, z, r: q(5/16/pi)*(3*z*z-r*r)/r**2, "dzx": lambda x, y, z, r: q(15/4/pi)*z*x/r**2, "dyz": lambda x, y, z, r: q(15/4/pi)*z*y/r**2,
     "dx2y2": lambda x, y, z, r: q(15/16/pi)*(x*x-y*y)/r**2, "dxy": lambda x, y, z, r: q(15/4/pi)*x*y/r**2,
     "fz3": lambda x, y, z, r: q(7/16/pi)*z*(5*z*z-3*r*r)/r**3, "fz2x": lambda x, y, z, r: q(21/32/pi)*x*(5*z*z-r*r)/r**3, "fyz2": lambda x, y, z, r: q(21/32/pi)*y*(5*z*z-r*r)/r**3,
     "fzx2y2": lambda x, y, z, r: q(105/16/pi)*z*(x*x-y*y)/r**3, "fxyz": lambda x, y, z, r: q(105/4/pi)*x*y*z/r**3,
     "fx3": lambda x, y, z, r: q(35/32/pi)*x*(x*x-3*y*y)/r**3, "fy3": lambda x, y, z, r: q(35/32/pi)*y*(3*x*x-y*y)/r**3}
TEN = {"s": "s", "px": "p$_x$", "py": "p$_y$", "pz": "p$_z$", "dz2": "d$_{z^2}$", "dzx": "d$_{zx}$", "dyz": "d$_{yz}$", "dx2y2": "d$_{x^2-y^2}$", "dxy": "d$_{xy}$",
       "fz3": "f$_{z^3}$", "fz2x": "f$_{z^2x}$", "fyz2": "f$_{yz^2}$", "fzx2y2": "f$_{(x^2-y^2)z}$", "fxyz": "f$_{xyz}$", "fx3": "f$_{x(x^2-3y^2)}$", "fy3": "f$_{y(3x^2-y^2)}$"}
def psi(n, t, x, y, z):
    r = np.sqrt(x*x+y*y+z*z)+1e-9; return R(n, "spdf".index(t[0]), r)*Y[t](x, y, z, r)

def he_cau():
    fig, ax = plt.subplots(figsize=(64*MM, 51*MM)); ax.set_axis_off(); ax.set_aspect("equal")
    ex, ey, ez = np.array([-.52, -.40]), np.array([1., -.10]), np.array([0., 1.])
    P = lambda x, y, z: x*ex+y*ey+z*ez
    th, ph = np.radians(42), np.radians(52); s = np.sin
    p = np.array([s(th)*np.cos(ph), s(th)*s(ph), np.cos(th)])*1.25
    for v, t, d in (((1.35, 0, 0), "$x$", (-.08, -.06)), ((0, 1.25, 0), "$y$", (.08, 0)), ((0, 0, 1.3), "$z$", (.0, .08))):
        w = P(*v); ax.annotate("", w, (0, 0), arrowprops=mui); ax.text(*(w+d), t, ha="center", va="center")
    w = P(*p); ax.annotate("", w, (0, 0), arrowprops=dict(mui, color=XANH, lw=1.4)); ax.plot(*w, "o", color=DO, ms=5); ax.text(w[0]+.06, w[1]+.05, r"$P(r,\theta,\phi)$", color="k")
    f = P(p[0], p[1], 0); ax.plot(*zip(w, f), "--", color=XAM, lw=.8); ax.plot(*zip((0, 0), f), "--", color=XAM, lw=.8)
    ax.plot(*zip(f, P(p[0], 0, 0)), ":", color=XAM, lw=.8); ax.plot(*zip(f, P(0, p[1], 0)), ":", color=XAM, lw=.8)
    ax.text(*(w*.6+np.array([.05, -.06])), "$r$", color=XANH, ha="left")
    a = np.linspace(0, th, 40); A = np.array([P(.42*s(t)*np.cos(ph), .42*s(t)*s(ph), .42*np.cos(t)) for t in a]); ax.plot(*A.T, color=NAU, lw=1); ax.text(*(A[20]+(.035, .07)), r"$\theta$", color=NAU)
    a = np.linspace(0, ph, 40); A = np.array([P(.3*np.cos(t), .3*s(t), 0) for t in a]); ax.plot(*A.T, color=NAU, lw=1); ax.text(*(A[20]+(-.01, -.065)), r"$\phi$", color=NAU, ha="center", va="center")
    ax.text(*(P(p[0], 0, 0)+(-.05, .05)), r"$r\sin\theta\cos\phi$", ha="right", fontsize=7.5); ax.text(*(P(0, p[1], 0)+(.0, .06)), r"$r\sin\theta\sin\phi$", ha="left", fontsize=7.5)
    ax.plot(0, 0, "o", color="k", ms=4); ax.text(-.07, .06, "hạt nhân", ha="right", fontsize=7.5); ax.set(xlim=(-1.02, 1.42), ylim=(-.64, 1.42)); luu(fig, "ch1/figSpheCoordinates.pdf")

def hoa(ax, f, L, t0=0, xoay=False, nh=.6):
    """Đồ thị cực |f|, dương xanh nét liền, âm đỏ nét đứt, có dấu ở mỗi thuỳ."""
    t = np.linspace(0, 2*pi, 1441); v = f(t); x, y = (np.sin(t), np.cos(t)) if xoay else (np.cos(t), np.sin(t))
    for sg, m, ls in ((1, XANH, "-"), (-1, DO, "--")):
        r = np.where(sg*v > 0, sg*v, 0); ax.fill(r*x, r*y, color=m, alpha=.18, lw=0); r2 = np.where(sg*v >= -1e-9, abs(v), np.nan); ax.plot(r2*x, r2*y, ls, color=m, lw=1)
    a = abs(v); k = [i for i in range(1440) if a[i] >= a[i-1] and a[i] > a[i+1] and a[i] > .47]
    if a.std() < 1e-6: k = []
    for i in k: ax.text(nh*a[i]*x[i], nh*a[i]*y[i], "+" if v[i] > 0 else "−", ha="center", va="center", fontsize=7.5)
    ax.axhline(0, color=XAM, lw=.4, zorder=0); ax.axvline(0, color=XAM, lw=.4, zorder=0); ax.set(xlim=(-L, L), ylim=(-L, L)); ax.set_aspect("equal"); ax.set_axis_off()

def phuong_vi():
    fig, ax = plt.subplots(2, 3, figsize=(80*MM, 58*MM))
    for m in (1, 2, 3):
        for a, f, t in ((ax[0, m-1], np.cos, r"\cos"), (ax[1, m-1], np.sin, r"\sin")):
            hoa(a, lambda x: f(m*x), 1.12); a.set_title(f"${t}{' ' if m == 1 else m}\\phi$", pad=2)
    for a in ax[:1, 0]: a.text(1.12, .06, "$x$", fontsize=7.5, va="bottom", ha="right"); a.text(-.06, 1.12, "$y$", fontsize=7.5, va="top", ha="right")
    luu(fig, "ch1/figCosmphi.pdf")

def cuc():
    fig, ax = plt.subplots(2, 5, figsize=(100*MM, 48*MM)); lm = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3)]
    for (l, m), a in zip(lm, ax.flat):
        f = lambda t: (-1)**m*lpmv(m, l, np.cos(t))*np.where(np.sin(t) < 0, 1, 1)
        g = lambda t: (-1)**m*lpmv(m, l, np.cos(t if False else np.where(t > pi, 2*pi-t, t)))
        M = abs(g(np.linspace(0, pi, 999))).max(); hoa(a, lambda t: g(t)/M, 1.12, xoay=True); a.set_title(f"$P_{l}^{m}$", pad=2)
    ax[0, 1].text(.62, .98, "$z$", va="center", ha="center", fontsize=7.5); ax[0, 1].annotate("", (.36, 1.1), (.36, .75), arrowprops=mui); luu(fig, "ch1/figSphSin.pdf")

def to(tri, mau, N=None):
    n = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]) if N is None else N; n = n/(np.linalg.norm(n, axis=1)[:, None]+1e-12)
    l = np.array([-.4, -.7, .75]); l /= np.linalg.norm(l); sh = np.clip(np.abs(n@l), 0, 1)*.55+.45
    return np.clip(sh[:, None]*mau+(sh[:, None]**12)*.22, 0, 1)
X3, D3 = np.array(matplotlib.colors.to_rgb("#1F6C9E")), np.array(matplotlib.colors.to_rgb("#D9786B"))
def khung(fig, o, L, el=20, az=-58):
    ax = fig.add_axes(o, projection="3d"); ax.patch.set_visible(False); ax.set_axis_off(); ax.set_box_aspect((1, 1, 1)); ax.set(xlim=(-L, L), ylim=(-L, L), zlim=(-L, L)); ax.view_init(el, az); return ax
def mat_goc(ax, t):
    a, b = np.meshgrid(np.linspace(0, pi, 91), np.linspace(0, 2*pi, 145), indexing="ij"); x, y, z = np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a); v = Y[t](x, y, z, 1.); r = abs(v)/abs(v).max()*(.6 if t == "s" else 1)
    P = np.stack([r*x, r*y, r*z], -1); Q = np.concatenate([np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([P[:-1, :-1], P[1:, 1:], P[:-1, 1:]], 2).reshape(-1, 3, 3)])
    s = np.tile(((v[:-1, :-1]+v[1:, 1:]) > 0).ravel(), 2); c = np.where(s[:, None], to(Q, X3), to(Q, D3)); ax.add_collection3d(Poly3DCollection(Q, facecolors=c, edgecolors="none", rasterized=True, clip_on=False))
def truc3(ax, L, ten=True):
    for v, t in (((1, 0, 0), "$x$"), ((0, 1, 0), "$y$"), ((0, 0, 1), "$z$")):
        v = np.array(v)*L; ax.plot(*zip((0, 0, 0), v), color=XAM, lw=.6, zorder=0); ax.text(*(v*1.16), t, fontsize=7.5, ha="center", va="center")
def dieu_hoa():
    for ten, hang, h in (("figHY", (("s", "pz", "px", "py"), ("dz2", "dzx", "dyz", "dx2y2", "dxy")), (105, 53)), ("figHY1", (("fz3", "fz2x", "fyz2", "fzx2y2"), ("fxyz", "fx3", "fy3")), (100, 54))):
        fig = plt.figure(figsize=(h[0]*MM, h[1]*MM), layout="none"); w = 1/5 if ten == "figHY" else 1/4
        for i, ds in enumerate(hang):
            o = (1-len(ds)*w)/2 if ten == "figHY1" else 0
            for j, t in enumerate(ds):
                x0 = o+j*w+(.1 if ten == "figHY" and i == 0 else 0); ax = khung(fig, [x0-.02, .5-.5*i+.06, w+.04, .46], .74); mat_goc(ax, t); fig.text(x0+w/2, .5-.5*i+.012, TEN[t], ha="center", fontsize=8.5)
        ax = khung(fig, [.86, .56, .15, .4], .8) if ten == "figHY" else khung(fig, [.86, .04, .15, .4], .8)
        truc3(ax, .75); luu(fig, f"ch1/{ten}.pdf", dpi=400)

def the_hieu_dung():
    fig, (a, b) = plt.subplots(1, 2, figsize=(105*MM, 52*MM), width_ratios=(1.35, 1)); r = np.linspace(.05, 26, 3000)
    for l, m, ls in ((0, XANH, "-"), (1, DO, "--"), (2, LUC, "-.")): a.plot(r, l*(l+1)/r**2-2/r, ls, color=m, label=f"$l={l}$")
    for n in (1, 2, 3):
        E = -1/n**2; a.plot([0, 26], [E, E], color=XAM, lw=.6, ls=":"); a.text(26.4, E, f"$n={n}$", ha="left", va="center", fontsize=7.5)
    a.axhline(0, color="k", lw=.5); a.set(xlim=(0, 26), ylim=(-1.2, .55), xlabel="$r/a_0$", ylabel=r"$V_\mathrm{hd}$ (Ry)"); a.legend(loc="upper right", ncols=3, columnspacing=.8, handlelength=1.6, handletextpad=.4); a.set_yticks([-1, -.5, 0, .5]); phay(a, "y"); a.set_title("(a)", loc="left")
    for n in range(1, 5):
        for l in range(n):
            b.plot([l-.34, l+.34], [-1/n**2]*2, color=(XANH, DO, LUC, NAU)[l], lw=1.6)
            if n < 4: b.text(l, -1/n**2-.018, f"{n}{'spdf'[l]}", ha="center", va="top", fontsize=7.5)
        b.text(-.5, -1/n**2+(0, 0, 0, -.012, .02)[n], f"{n}", ha="right", va="center", fontsize=7.5)
    b.text(-.55, .03, "$n$", ha="right", fontsize=8); b.set(xlim=(-.9, 3.6), ylim=(-1.12, .06), xlabel="$l$"); b.set_xticks(range(4)); b.set_yticks([-1, -.5, 0]); b.yaxis.tick_right(); b.yaxis.set_label_position("right"); b.spines["left"].set_visible(False); b.spines["right"].set_visible(True); phay(b, "y"); b.set_ylabel("$E$ (Ry)"); b.set_title("(b)", loc="left")
    luu(fig, "ch1/figVeff.pdf")

def ban_kinh():
    fig, ax = plt.subplots(3, 2, figsize=(88*MM, 66*MM), sharex="row"); st = ((XANH, "-"), (DO, "--"), (LUC, "-."))
    for n, L in ((1, 7), (2, 16), (3, 28)):
        r = np.linspace(0, L, 900); a, b = ax[n-1]
        for l in range(n):
            m, ls = st[l]; a.plot(r, R(n, l, r), ls, color=m, label=f"$R_{{{n}{l}}}$"); b.plot(r, (r*R(n, l, r))**2, ls, color=m, label=f"{n}{'spd'[l]}")
        a.axhline(0, color="k", lw=.5); kl = dict(loc="upper right", bbox_to_anchor=(1.04, 1.12), labelspacing=.25, handlelength=1.5, columnspacing=.8, handletextpad=.5); a.legend(**kl, ncols=2 if n == 3 else 1); b.legend(**kl, ncols=n if n == 3 else 1); a.set_xlim(0, L*(1.12 if n == 3 else 1)); a.set_xticks(((0, 2, 4, 6), (0, 5, 10, 15), (0, 10, 20, 30))[n-1]); a.set_ylabel(r"$R\;(a_0^{-3/2})$"); b.set_ylabel(r"$P\;(a_0^{-1})$"); b.set_ylim(0, (.65, .235, .15)[n-1]); a.set_yticks(((0, 1, 2), (0, .2, .4, .6), (0, .2, .4))[n-1]); b.set_yticks(((0, .2, .4, .6), (0, .1, .2), (0, .05, .1))[n-1]); phay(a, "y"); phay(b, "y", 2 if n == 3 else 1)
    b = ax[0, 1]; b.plot([1, 1], [0, R(1, 0, 1)**2], ":", color=XAM, lw=.9); b.plot([1.5, 1.5], [0, (1.5*R(1, 0, 1.5))**2], ":", color=XAM, lw=.9)
    b.annotate(r"$\langle r\rangle=1{,}5\,a_0$", (1.5, .3), (2.75, .33), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", color=XAM, lw=.6)); b.annotate(r"$r=a_0$", (1, .541), (1.75, .59), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", color=XAM, lw=.6))
    for a in ax[2]: a.set_xlabel("$r/a_0$")
    ax[0, 0].set_title("(a) hàm bán kính"); ax[0, 1].set_title("(b) xác suất"); luu(fig, "ch1/figRadialFunctions.pdf")

def ben_vung():
    fig, ax = plt.subplots(1, 3, figsize=(105*MM, 41*MM), sharey=True); a = np.linspace(.03, 5, 900)
    for q_, T, V, t in ((ax[0], 1/a**2, -2/a, r"(a) $V\propto-1/r$"), (ax[1], 1/a**2, -1.5/a**2, r"(b) $V\propto-1/r^2$"), (ax[2], 1/a**2, -.9/a**3, r"(c) $V\propto-1/r^3$")):
        q_.plot(a, T, "--", color=DO, lw=1); q_.plot(a, V, "-.", color=LUC, lw=1); q_.plot(a, T+V, color=XANH, lw=1.8); q_.axhline(0, color="k", lw=.5); q_.set(xlim=(0, 4), ylim=(-2.6, 2.6), xlabel="$a$"); q_.set_xticks([]); q_.set_yticks([]); q_.set_title(t)
    q_ = ax[0]; q_.plot(1, -1, "o", color=XANH, ms=4); q_.plot([1, 1], [0, -1], ":", color=XAM, lw=.8); q_.text(1, .1, r"$a_0$", fontsize=7.5, ha="center"); q_.text(.95, 1.5, "động năng", color=DO, fontsize=7.5); q_.text(1.25, -2.2, "thế năng", color=LUC, fontsize=7.5); q_.annotate("tổng", (2.6, -.62), (2.5, .75), color=XANH, fontsize=7.5, ha="left", arrowprops=dict(arrowstyle="-", color=XANH, lw=.6))
    for q_, x0, x1 in ((ax[1], 1.75, 1.15), (ax[2], 1.95, 1.35)):
        q_.annotate("", (x1, -2.35), (x0, -1.15), arrowprops=dict(mui, color=XANH)); q_.text(x0+.05, -1.75, "rơi vào tâm", fontsize=7.5)
    ax[0].set_ylabel("năng lượng"); luu(fig, "ch1/figBenVung.pdf")

hop = dict(facecolor="w", edgecolor="none", alpha=.75, pad=.8)
def cat(ax, n, t, mp, L, ten=None):
    u = np.linspace(-L, L, 401); U, V = np.meshgrid(u, u); o = 0*U; d = U/np.sqrt(2)
    W = {"xz": lambda: psi(n, t, U, o, V), "xy": lambda: psi(n, t, U, V, o), "dz": lambda: psi(n, t, d, d, V)}[mp](); M = np.sort(abs(W).ravel())[int(.997*W.size)]; W = np.sign(W)*(abs(W)/M)**.6
    ax.contourf(U, V, W, np.linspace(-1, 1, 41), cmap=HAIDAU, extend="both", zorder=0)
    m = np.array([.25, .45, .65, .85]); ax.contour(U, V, W, m, colors=XANH, linewidths=.5); ax.contour(U, V, W, -m[::-1], colors=DO, linewidths=.5, linestyles="--")
    if n > 1 or t != "s": ax.contour(U, V, W, [0], colors="k", linewidths=.5, linestyles=":")
    ax.plot(0, 0, ".", color="k", ms=2); ax.set_aspect("equal"); ax.set_xticks([-L*.75, 0, L*.75]); ax.set_xticklabels([so(-L*.75, 0), "0", so(L*.75, 0)]); ax.set_yticks([]); ax.tick_params(length=2, pad=1.5, labelsize=7)
    for s in ax.spines.values(): s.set_visible(True); s.set_color("#BBBBBB")
    k = "xy" if mp == "xy" else "xz"; ax.text(.96, .03, {"dz": "$x=y$"}.get(mp, f"${k[0]}$"), transform=ax.transAxes, ha="right", fontsize=7.5, bbox=hop); ax.text(.04, .97, f"${k[1]}$", transform=ax.transAxes, va="top", fontsize=7.5, bbox=hop); ax.set_title(ten or f"{n}{TEN[t]}", pad=2)
def mat_cat_123():
    fig, ax = plt.subplots(2, 4, figsize=(105*MM, 64*MM))
    for a, (n, t, mp, L) in zip(ax.flat, ((1, "s", "xz", 4), (2, "s", "xz", 12), (2, "pz", "xz", 12), (3, "s", "xz", 24), (3, "pz", "xz", 24), (3, "dz2", "xz", 24), (3, "dzx", "xz", 24), (3, "dx2y2", "xy", 24))): cat(a, n, t, mp, L)
    luu(fig, "ch1/figAO/figPro.pdf")
def mat_cat_4():
    fig, ax = plt.subplots(2, 4, figsize=(105*MM, 64*MM))
    for a, (t, mp) in zip(ax.flat, (("s", "xz"), ("pz", "xz"), ("dz2", "xz"), ("dzx", "xz"), ("fz3", "xz"), ("fz2x", "xz"), ("fxyz", "dz"), ("fx3", "xy"))): cat(a, 4, t, mp, 40)
    luu(fig, "ch1/figAO/figPro4.pdf")

def dam_may():
    """Hàng trên: 2000 phép đo, chấm nhỏ. Hàng dưới: mật độ chiếu lên mặt xz, các dải chứa 30, 60, 90 % số phép đo."""
    g = np.random.default_rng(11); fig, ax = plt.subplots(2, 4, figsize=(112*MM, 62*MM), sharex="col")
    for k, (n, t, L) in enumerate(((1, "s", 4), (2, "s", 12), (2, "pz", 12), (3, "dz2", 24))):
        a, b = ax[:, k]; u = np.linspace(-L, L, 201); h = u[1]-u[0]; yy = np.linspace(0, 1.6*L, 161)+1e-4
        U, V = np.meshgrid(u, u, indexing="ij"); D = 0*U
        for i, y in enumerate(yy): D += (1 if i else .5)*psi(n, t, U+1e-6, y, V+1e-6)**2
        D *= 2*(yy[1]-yy[0]); print(n, t, "chuẩn hoá", round(D.sum()*h*h, 3))
        q = np.sort(D.ravel())[::-1]; c = np.cumsum(q)*h*h; lv = [q[np.searchsorted(c, p)] for p in (.9, .6, .3)]
        P = np.empty((0, 3)); M = psi(n, t, *(np.array([[1e-6]]*3)))[0]**2 if t == "s" else (psi(n, t, *g.uniform(-L, L, (3, 400000)))**2).max()*1.03
        while len(P) < 2000:
            w = g.uniform(-1.6*L, 1.6*L, (3, 1000000)); m = g.uniform(0, M, w.shape[1]) < psi(n, t, *w)**2; P = np.vstack([P, w[:, m].T])
        P = P[:2000]; a.scatter(P[:, 0], P[:, 2], s=.32, color=XANH, lw=0)
        b.contourf(U, V, D, [*lv, D.max()*1.01], colors=["#D9E6F0", "#9CC0D8", XANH]); b.contour(U, V, D, lv, colors="k", linewidths=.4)
        v = {4: 3, 12: 9, 24: 18}[L]
        for z in (a, b):
            z.set(xlim=(-L, L), ylim=(-L, L)); z.set_aspect("equal"); z.set_yticks([]); z.set_xticks([-v, 0, v]); z.tick_params(labelsize=7, length=2, pad=1.5)
            for s in z.spines.values(): s.set_visible(True); s.set_color("#BBBBBB")
        b.set_xticklabels([so(-v, 0), "0", so(v, 0)]); b.set_xlabel("$x/a_0$", labelpad=1); a.set_title(f"{n}{TEN[t]}", pad=2)
    ax[0, 0].set_ylabel("2000 phép đo", fontsize=8); ax[1, 0].set_ylabel("rất nhiều phép đo", fontsize=8)
    luu(fig, "ch1/figAO/figP.pdf")
def dang_muc():
    from skimage.measure import marching_cubes
    ds = ((2, "pz"), (3, "pz"), (3, "dz2"), (3, "dxy"), (4, "pz"), (4, "dz2"), (4, "fz3"), (4, "fxyz")); fig = plt.figure(figsize=(100*MM, 58*MM), layout="none")
    for i, (n, t) in enumerate(ds):
        L = {2: 14, 3: 28, 4: 46}[n]; N = 96; u = np.linspace(-L, L, N); W = psi(n, t, *np.meshgrid(u, u, u, indexing="ij")); h = u[1]-u[0]
        p = np.sort((W**2).ravel())[::-1]; c = np.cumsum(p)/p.sum(); k = np.sqrt(p[np.searchsorted(c, .7)]); Q, C, B = [], [], 0
        for sg, m in ((1, X3), (-1, D3)):
            v, f, nm, _ = marching_cubes(sg*W, k, spacing=(h,)*3); tr = (v-L)[f]; Q.append(tr); C.append(to(tr, m)); B = max(B, abs(v-L).max())
        ax = khung(fig, [i % 4/4-.03, .5-.5*(i//4)+.05, .31, .47], B*(1.0 if t in ("dxy", "fxyz") else .78), el=16); ax.add_collection3d(Poly3DCollection(np.concatenate(Q), facecolors=np.concatenate(C), edgecolors="none", rasterized=True, clip_on=False)); fig.text((i % 4+.5)/4, .5-.5*(i//4)+.012, f"{n}{TEN[t]}", ha="center", fontsize=8.5)
    luu(fig, "ch1/figDangMuc.pdf", dpi=400)

def giong_hydro():
    fig, ax = plt.subplots(1, 2, figsize=(105*MM, 43*MM)); r = np.linspace(0, 14, 1400)
    for Z, m, ls in ((1, XANH, "-"), (2, DO, "--"), (3, LUC, "-.")):
        ax[0].plot(r, (r*R(1, 0, r, Z))**2, ls, color=m, label=f"$Z={Z}$"); ax[1].plot(r, (r*R(2, 0, r, Z))**2, ls, color=m, label=f"$Z={Z}$")
    ax[0].set(xlim=(0, 4), ylim=0, xlabel="$r/a_0$", ylabel=r"$P\;(a_0^{-1})$"); ax[1].set(xlim=(0, 13), ylim=0, xlabel="$r/a_0$"); ax[1].set_xticks([0, 4, 8, 12]); ax[0].set_title("(a) 1s"); ax[1].set_title("(b) 2s"); ax[0].legend(); ax[1].legend(); phay(ax[0], "y"); phay(ax[1], "y"); luu(fig, "ch1/figRadialFunctionsHydroLike.pdf")

def quay_theta():
    """Các mặt tròn xoay của |P_l^m(cos theta)|."""
    lm = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3)]; fig = plt.figure(figsize=(RONG, 2.25), layout="none")
    a, b = np.meshgrid(np.linspace(0, pi, 121), np.linspace(0, 2*pi, 121), indexing="ij")
    for k, (l, m) in enumerate(lm):
        i, j = divmod(k, 5); ax = khung(fig, [j/5-.02, .5-.5*i+.05, .24, .47], .74, el=16); v = (-1)**m*lpmv(m, l, np.cos(a)); r = abs(v)/abs(v).max()*(.62 if l == 0 else 1)
        P = np.stack([r*np.sin(a)*np.cos(b), r*np.sin(a)*np.sin(b), r*np.cos(a)], -1); Q = np.concatenate([np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([P[:-1, :-1], P[1:, 1:], P[:-1, 1:]], 2).reshape(-1, 3, 3)])
        s = np.tile(((v[:-1, :-1]+v[1:, 1:]) > 0).ravel(), 2); ax.add_collection3d(Poly3DCollection(Q, facecolors=np.where(s[:, None], to(Q, X3), to(Q, D3)), edgecolors="none", rasterized=True, clip_on=False))
        fig.text(j/5+.1, .5-.5*i+.012, f"$P_{l}^{m}$", ha="center", fontsize=8.5)
    luu(fig, "ch1/figHarmonics.pdf", dpi=400)

def ban_do():
    """R_nl và P_nl trên mặt phẳng z=0, độ lớn mã hoá bằng màu."""
    st = [(1, 0, 4), (2, 0, 12), (2, 1, 12), (3, 0, 25), (3, 1, 25), (3, 2, 25)]; fig, ax = plt.subplots(2, 6, figsize=(120*MM, 50*MM))
    for j, (n, l, L) in enumerate(st):
        u = np.linspace(-L, L, 301); U, V = np.meshgrid(u, u); r = np.hypot(U, V)+1e-9; W = R(n, l, r); Pm = (r*W)**2; M = abs(W).max(); W = np.sign(W)*(abs(W)/M)**.45
        ax[0, j].pcolormesh(U, V, W, cmap=HAIDAU, vmin=-1, vmax=1, rasterized=True, shading="gouraud"); ax[1, j].pcolormesh(U, V, Pm/Pm.max(), cmap=MOTDAU, vmin=0, vmax=1, rasterized=True, shading="gouraud")
        ax[0, j].set_title(f"{n}{'spd'[l]}", pad=3)
        for a in ax[:, j]:
            a.set_aspect("equal"); a.set(xlim=(-L, L), ylim=(-L, L)); a.set_yticks([]); a.set_xticks([-{4: 3, 12: 10, 25: 20}[L], 0, {4: 3, 12: 10, 25: 20}[L]]); a.spines[["top", "right"]].set_visible(True); a.tick_params(labelsize=7)
            [x.set_linewidth(.4) for x in a.spines.values()]
        ax[0, j].set_xticklabels([]); ax[1, j].set_xlabel("$x/a_0$", labelpad=1)
    ax[0, 0].set_ylabel("$R_{nl}$"); ax[1, 0].set_ylabel("$P_{nl}$"); luu(fig, "ch1/figP1s2s.pdf")

def r_kappa():
    f = lambda r: r*np.exp(-r/2); k = .45; r1 = brentq(lambda r: f(r)-k, .01, 2); r2 = brentq(lambda r: f(r)-k, 2, 12); print("r1, r2 =", r1, r2)
    fig, ax = plt.subplots(figsize=(62*MM, 39*MM)); r = np.linspace(0, 10, 600); ax.plot(r, f(r), color=XANH); ax.axhline(k, color=DO, ls="--", lw=1); ax.plot([r1, r2], [k, k], "o", color=DO, ms=4)
    for x, t in ((r1, "$r_1=0{,}61$"), (r2, "$r_2=4{,}69$")): ax.plot([x, x], [0, k], ":", color=XAM, lw=.9)
    ax.text(r1+.15, .05, "$r_1=0{,}61$", fontsize=7.5); ax.text(r2+.15, .05, "$r_2=4{,}69$", fontsize=7.5); ax.text(9.9, k+.02, r"$\kappa=0{,}45$", ha="right", fontsize=7.5, color=DO); ax.text(3.0, .69, r"$r\,\mathrm{e}^{-r/2}$", fontsize=8.5, color=XANH)
    ax.set(xlim=(0, 10), ylim=(0, .8), xlabel="$r/a_0$"); phay(ax, "y"); ax.set_yticks([0, .2, .4, .6, .8]); phay(ax, "y"); luu(fig, "ch1/figRKappa.pdf")


def carbon():
    """(a) mức 2s, 2p của nguyên tử carbon tự do; (b) hai mức ion hoá của methane; năng lượng theo thực nghiệm."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(88*MM, 48*MM), sharey=True); e = lambda ax, x, E, m, d: ax.annotate("", (x, E+d), (x, E-d), arrowprops=dict(arrowstyle="-|>", color=m, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7))
    def muc(ax, x, E, n, el, m, w=.11):
        for i in range(n):
            u = x+(i-(n-1)/2)*.27; ax.plot([u-w, u+w], [E, E], color=m, lw=1.8)
            for k, d in enumerate(el[i]): e(ax, u+(k-.5*(len(el[i])-1))*.09, E+1.5, "k", 1.25*d)
    muc(a, .22, -19.4, 1, [(1, -1)], XANH); muc(a, .62, -10.7, 3, [(1,), (1,), ()], DO); a.text(.04, -19.4, "2s", ha="right", va="center"); a.text(1.05, -10.7, "2p", va="center"); a.set_title("(a) nguyên tử C tự do")
    muc(b, .22, -23, 1, [(1, -1)], XANH); muc(b, .62, -14, 3, [(1, -1)]*3, DO); b.text(.4, -23, "−23 eV", va="center", fontsize=7.5); b.text(1.05, -14, "−14 eV", va="center", fontsize=7.5); b.set_title("(b) phân tử CH$_4$")
    for x in (a, b): x.set(xlim=(-.2, 1.4), ylim=(-25.5, -6.5)); x.set_xticks([]); x.spines["bottom"].set_visible(False)
    a.set_yticks([-25, -20, -15, -10]); phay(a, "y", 0); b.spines["left"].set_visible(False); b.tick_params(left=False); a.set_ylabel("$E$ (eV)"); luu(fig, "ch1/figCHybrid.pdf")

def cat_lai_hoa():
    import ch05_hybridization as H
    fig, ax = plt.subplots(1, 4, figsize=(105*MM, 32*MM)); c = {"sp11": "sp", "sp21": "sp$^2$", "sp31": "sp$^3$"}
    for a, t in zip(ax, ("s", "sp11", "sp21", "sp31")):
        if t == "s": H.LH["s"] = (1, 0, 0, 0)
        H.mat_cat(t, a); a.set_title({"s": "2s"}.get(t) or c[t], pad=2)
    luu(fig, "ch1/figHybrid/cat_lai_hoa.pdf")

def nam_buoc():
    """Sơ đồ năm bước nối kí hiệu (bên trái) với vạch đỏ đo được trong phòng thí nghiệm (bên phải). Đơn vị vẽ: mm."""
    from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Polygon
    W, Hh = 118, 76; fig = plt.figure(figsize=(W/25.4, Hh/25.4), layout="none")
    ax = fig.add_axes([0, 0, 1, 1]); ax.set(xlim=(0, W), ylim=(0, Hh)); ax.set_axis_off()
    mui = lambda a, b, **k: ax.annotate("", b, a, arrowprops=dict(arrowstyle=k.pop("kieu", "-|>"), shrinkA=0, shrinkB=0, mutation_scale=7, **k))
    ax.text(15, 73, "Trên giấy: kí hiệu", ha="center", fontsize=8.5, weight="bold")
    ax.text(100.5, 73, "Trong phòng thí nghiệm", ha="center", fontsize=8.5, weight="bold")
    # bên trái: ba mức năng lượng đầu tiên, không theo tỉ lệ
    for y, n in ((16, 1), (42, 2), (59, 3)):
        ax.plot([4, 23], [y, y], color="k", lw=1); ax.text(24, y, f"$E_{n}$", va="center", fontsize=8.5)
    ax.text(4, 60.2, r"$\psi_{3\mathrm{p}}$", fontsize=8.5); ax.text(4, 43.2, r"$\psi_{2\mathrm{s}}$", fontsize=8.5)
    mui((17, 59), (17, 42), color=DO, lw=1.8); ax.text(18, 50.5, "đỏ", color=DO, va="center", fontsize=7.5)
    mui((10, 59), (10, 16), color=XAM, lw=.9, ls=(0, (3, 2))); ax.text(11, 29, "103 nm", color=XAM, va="center", fontsize=7.5)
    ax.text(15, 6, r"$\lambda=\dfrac{hc}{E_3-E_2}$", ha="center", va="center", fontsize=10)
    # bên phải: ống phóng điện, khe, cách tử, màn
    ax.add_patch(FancyBboxPatch((91, 62), 23, 5, boxstyle="round,pad=0,rounding_size=2.5", fc="#F0C9C0", ec="k", lw=.8))
    for x in (91, 112.2): ax.add_patch(Rectangle((x, 63.2), 1.8, 2.6, fc="#6B6B6B", ec="none"))
    ax.text(102.5, 68.3, "đèn hydrogen", ha="center", fontsize=7.5)
    mui((102.5, 62), (102.5, 53), color=DO, lw=1.2)
    for a, b in ((93, 101.7), (103.3, 112)): ax.plot([a, b], [53, 53], color="k", lw=2)
    ax.text(112, 54.2, "khe", ha="right", fontsize=7.5)
    ax.plot([102.5, 102.5], [53, 42], color=DO, lw=1.2)
    ax.add_patch(Rectangle((94, 40), 17, 2, fc="#DDDDDD", ec="k", lw=.6, hatch="||||||"))
    ax.text(112, 43.5, "cách tử", ha="right", fontsize=7.5)
    x_ = lambda lam: 90+26*(lam-395)/(680-395)
    for lam in (410, 434, 486, 656):
        m = DO if lam == 656 else XANH
        ax.plot([102.5, x_(lam)], [40, 24], color=m, lw=1.2 if lam == 656 else .6)
    ax.add_patch(Rectangle((89, 14), 28, 10, fc="white", ec="k", lw=.8))
    for lam in (410, 434, 486, 656):
        ax.plot([x_(lam)]*2, [14.6, 23.4], color=DO if lam == 656 else XANH, lw=2.2 if lam == 656 else 1)
    for lam in (486, 656): ax.text(x_(lam), 11, f"{lam}", ha="center", fontsize=7.5, color=DO if lam == 656 else XANH)
    ax.text(89, 11, "nm", ha="left", fontsize=7.5)
    ax.text(102.5, 5, "máy quang phổ", ha="center", fontsize=7.5)
    # ở giữa: năm bước
    buoc = (("Kí hiệu nào là vật nào", "từ trường tách vạch: $\\psi$ nói về điện tử"),
            ("Gán số đo cho kí hiệu", "hiệu chuẩn máy, kèm sai số"),
            ("Xác suất là tần suất", "đếm trên rất nhiều nguyên tử"),
            ("Bỏ phần tuỳ cách viết", "so $E_3-E_2$, không so riêng $E_2$"),
            ("So sánh rồi sửa mô hình", "656,11 → 656,47 nm; đo: 656,46 nm"))
    for i, (a, b) in enumerate(buoc):
        y = 63-13.6*i
        mui((34, y), (85, y), color=XANH, lw=1, kieu="<|-|>")
        ax.add_patch(Circle((59.5, y), 2.5, fc=XANH, ec="none", zorder=3)); ax.text(59.5, y-.1, f"{i+1}", color="white", ha="center", va="center", fontsize=8, weight="bold", zorder=4)
        ax.text(59.5, y+3.5, a, ha="center", fontsize=8, weight="bold"); ax.text(59.5, y-5.8, b, ha="center", fontsize=7.5)
    luu(fig, "ch1/figNamBuoc.pdf")

def yukawa():
    """Mức 2s và 2p khi thế năng bị che chắn V=-(2/r)exp(-r/lam) (Ry), so với Coulomb."""
    from scipy.sparse import diags; from scipy.sparse.linalg import eigsh
    N, L = 6000, 60; h = L/(N+1); r = h*np.arange(1, N+1); La = np.r_[2.2:12:12j, 14:42:10j]; E = []
    for lam in La:
        z = []
        for l, k in ((0, 2), (1, 1)): z.append(np.sort(eigsh(diags([2/h**2+l*(l+1)/r**2-2/r*np.exp(-r/lam), -np.ones(N-1)/h**2, -np.ones(N-1)/h**2], [0, 1, -1]), k=k, sigma=-1.1 if l == 0 else -.3, which="LM")[0]))
        E.append((z[0][0], z[0][1], z[1][0]))
    E = np.array(E); print(np.c_[La, E].round(4))

if __name__ == "__main__":
    ds = sys.argv[1:] or ["he_cau", "phuong_vi", "cuc", "dieu_hoa", "the_hieu_dung", "ban_kinh", "ben_vung", "mat_cat_123", "mat_cat_4", "dam_may", "r_kappa", "ban_do", "dang_muc", "giong_hydro", "carbon", "cat_lai_hoa", "nam_buoc"]
    for t in ds: globals()[t]()
