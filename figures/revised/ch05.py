"""Hình của chương 5 vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
from figure_style import *; import figure_style
from pathlib import Path
figure_style.RA=figure_style.RA/"ch1"
from ch05_hydrogen import *
from ch05_hydrogen import mui

def he_cau():
    fig, ax = plt.subplots(figsize=(64*MM, 51*MM)); ax.set_axis_off(); ax.set_aspect("equal")
    ex, ey, ez = np.array([-.52, -.40]), np.array([1., -.10]), np.array([0., 1.])
    P = lambda x, y, z: x*ex+y*ey+z*ez
    th, ph = np.radians(42), np.radians(52); s = np.sin
    p = np.array([s(th)*np.cos(ph), s(th)*s(ph), np.cos(th)])*1.25
    for v, t, d in (((1.35, 0, 0), "$x$", (-.08, -.06)), ((0, 1.25, 0), "$y$", (.08, 0)), ((0, 0, 1.3), "$z$", (.0, .08))):
        w = P(*v); ax.annotate("", w, (0, 0), arrowprops=mui); ax.text(*(w+d), t, ha="center", va="center")
    w = P(*p); ax.annotate("", w, (0, 0), arrowprops=dict(mui, color=XANH, lw=1.4)); ax.plot(*w, "o", color=DO, ms=5); ax.text(w[0]+.06, w[1]+.05, r"$P(r,\theta,\phi)$", color="k")
    f = P(p[0], p[1], 0); ax.plot(*zip(w, f), "--", color="k", lw=.7); ax.plot(*zip((0, 0), f), "--", color="k", lw=.7)
    ax.plot(*zip(f, P(p[0], 0, 0)), ":", color="k", lw=.9); ax.plot(*zip(f, P(0, p[1], 0)), ":", color="k", lw=.9)
    ax.text(*(w*.86+np.array([-.05, .05])), "$r$", color=XANH, ha="right", va="center")
    a = np.linspace(0, th, 40); A = np.array([P(.42*s(t)*np.cos(ph), .42*s(t)*s(ph), .42*np.cos(t)) for t in a]); ax.plot(*A.T, color=NAU, lw=1); ax.text(*(A[20]+(.035, .07)), r"$\theta$", color=NAU)
    a = np.linspace(0, ph, 40); A = np.array([P(.22*np.cos(t), .22*s(t), 0) for t in a]); ax.plot(*A.T, color=NAU, lw=1); ax.text(*(A[20]+(.0, -.072)), r"$\phi$", color=NAU, fontsize=8, ha="center", va="center")
    ax.text(*(P(p[0], 0, 0)+(-.05, .05)), r"$r\sin\theta\cos\phi$", ha="right", fontsize=7.5); ax.text(*(P(0, p[1], 0)+(.06, .06)), r"$r\sin\theta\sin\phi$", ha="left", fontsize=7.5)
    ax.plot(0, 0, "o", color="k", ms=4); ax.text(-.07, .06, "hạt nhân", ha="right", fontsize=7.5); ax.set(xlim=(-1.02, 1.42), ylim=(-.64, 1.42)); luu(fig, "figSpheCoordinates.pdf")

def the_hieu_dung():
    fig, (a, b) = plt.subplots(1, 2, figsize=(112*MM, 56*MM), width_ratios=(1.35, 1), sharey=True, gridspec_kw=dict(wspace=.0)); r = np.linspace(.05, 26, 3000)
    for l, m, ls in ((0, XANH, "-"), (1, DO, "--"), (2, LUC, "-.")): a.plot(r, l*(l+1)/r**2-2/r, ls, color=m, label=f"$l={l}$")
    for n in (1, 2, 3):
        E = -1/n**2; a.plot([0, 26], [E, E], color=XAM, lw=.7, ls=":"); b.plot([-.9, 3.6], [E, E], color=XAM, lw=.7, ls=":")
    a.axhline(0, color="k", lw=.5); b.axhline(0, color="k", lw=.5)
    a.set(xlim=(0, 26), ylim=(-1.14, .62), xlabel="$r/a_0$", ylabel="năng lượng (Ry)"); a.legend(loc="center right", bbox_to_anchor=(1, .33), handlelength=2, handletextpad=.4); a.set_yticks([-1, -.5, 0, .5]); phay(a, "y"); a.set_title("(a) thế năng hiệu dụng")
    for n in range(1, 5):
        for l in range(n):
            b.plot([l-.34, l+.34], [-1/n**2]*2, color=(XANH, DO, LUC, NAU)[l], lw=1.6)
            if n < 4: b.text(l, -1/n**2-.025, f"{n}{'spdf'[l]}", ha="center", va="top", fontsize=7.5)
        b.text(3.68, -1/n**2+(0, 0, 0, -.03, .035)[n], f"$n={n}$", ha="left", va="center", fontsize=7.5)
    b.set(xlim=(-.9, 3.6), xlabel="$l$"); b.set_xticks(range(4)); b.tick_params(left=False, labelleft=False); b.spines["left"].set_visible(False); b.set_title("(b) các mức năng lượng")
    luu(fig, "figVeff.pdf")

def ban_kinh():
    fig, ax = plt.subplots(3, 2, figsize=(110*MM, 76*MM), sharex="row"); st = ((XANH, "-"), (DO, "--"), (LUC, "-."))
    for n, L in ((1, 7), (2, 16), (3, 28)):
        r = np.linspace(0, L, 900); a, b = ax[n-1]
        for l in range(n):
            m, ls = st[l]; a.plot(r, R(n, l, r), ls, color=m, label=f"$R_{{{n}{l}}}$"); b.plot(r, (r*R(n, l, r))**2, ls, color=m, label=f"{n}{'spd'[l]}")
        a.axhline(0, color="k", lw=.5); a.legend(loc="upper right", bbox_to_anchor=(1.03, 1.08), labelspacing=.25, handlelength=1.6, handletextpad=.5); b.legend(loc="upper left", bbox_to_anchor=(.99, 1.08), labelspacing=.25, handlelength=1.6, handletextpad=.5)
        a.set_xlim(0, L); a.set_xticks(((0, 2, 4, 6), (0, 5, 10, 15), (0, 10, 20))[n-1]); a.set_ylabel(r"$R\;(a_0^{-3/2})$"); b.set_ylabel(r"$P\;(a_0^{-1})$"); b.set_ylim(0, (.6, .22, .115)[n-1]); a.set_yticks(((0, 1, 2), (0, .2, .4, .6), (0, .2, .4))[n-1]); b.set_yticks(((0, .2, .4, .6), (0, .1, .2), (0, .05, .1))[n-1]); phay(a, "y"); phay(b, "y", 2 if n == 3 else 1)
    b = ax[0, 1]; b.plot([1, 1], [0, R(1, 0, 1)**2], ":", color="k", lw=.8); b.plot([1.5, 1.5], [0, (1.5*R(1, 0, 1.5))**2], ":", color="k", lw=.8)
    b.annotate(r"$\langle r\rangle=1{,}5\,a_0$", (1.5, .3), (3.1, .3), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", color=XAM, lw=.6)); b.annotate(r"$r=a_0$", (1, .541), (2.3, .541), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", color=XAM, lw=.6))
    for a in ax[2]: a.set_xlabel("$r/a_0$")
    ax[0, 0].set_title("(a) hàm bán kính"); ax[0, 1].set_title("(b) xác suất"); luu(fig, "figRadialFunctions.pdf")

def quay_theta():
    lm = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]; W, H = 120, 27; fig = plt.figure(figsize=(W*MM, H*MM), layout="none")
    a, b = np.meshgrid(np.linspace(0, pi, 121), np.linspace(0, 2*pi, 121), indexing="ij")
    for j, (l, m) in enumerate(lm):
        ax = khung(fig, [(j*20-2)/W, 3/H, 24/W, 24/H], .74, el=16); v = (-1)**m*lpmv(m, l, np.cos(a)); r = abs(v)/abs(v).max()*(.62 if l == 0 else 1)
        P = np.stack([r*np.sin(a)*np.cos(b), r*np.sin(a)*np.sin(b), r*np.cos(a)], -1); Q = np.concatenate([np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([P[:-1, :-1], P[1:, 1:], P[:-1, 1:]], 2).reshape(-1, 3, 3)])
        s = np.tile(((v[:-1, :-1]+v[1:, 1:]) > 0).ravel(), 2); ax.add_collection3d(Poly3DCollection(Q, facecolors=np.where(s[:, None], to(Q, X3), to(Q, D3)), edgecolors="none", rasterized=True, clip_on=False))
        fig.text((j*20+10)/W, 1/H, f"$P_{l}^{m}$", ha="center", fontsize=8.5)
    luu(fig, "figHarmonics.pdf", dpi=400)

def goc_lien_ket():
    fig, ax = plt.subplots(figsize=(2.55, 1.75)); w = np.linspace(.001, .5, 400); ax.plot(100*w, np.degrees(np.arccos(-w/(1-w))), color=XANH)
    for a, t, dx, dy, ha in ((180, "sp", -1.5, -3, "right"), (120, "sp$^2$", -1.3, 5, "right"), (109.471, "sp$^3$ (CH$_4$)", -1.5, 6, "right")):
        c = -np.cos(np.radians(a)); x = 100*c/(1+c); ax.plot(x, a, "o", color=XANH, ms=5); ax.text(x+dx, a+dy, t, ha=ha, fontsize=7.5)
    for a, t, dx, dy in ((104.5, "H$_2$O", 1.8, -9.5), (92.1, "H$_2$S", 1.8, -8.5)):
        c = -np.cos(np.radians(a)); x = 100*c/(1+c); ax.plot(x, a, "s", color=DO, ms=4.5); ax.text(x+dx, a+dy, t, fontsize=7.5, color=DO)
    ax.set(xlim=(0, 53), ylim=(82, 186), xlabel="tỉ phần s trong mỗi hàm lai hoá (%)", ylabel="góc giữa hai hàm (độ)"); ax.set_yticks([90, 120, 150, 180]); luu(fig, "goc_lai_hoa.pdf")
def kim_cuong_graphene():
    """Hàm vẽ cũ trong ch05_hybridization.py, chỉ đưa hai nhãn (a), (b) lên trên và hạ hai hình xuống."""
    import inspect, sys, types
    if "skimage" not in sys.modules:                       # máy này không có skimage; hình này không dùng đến marching_cubes
        m = types.ModuleType("skimage.measure"); m.marching_cubes = None; sys.modules["skimage"] = types.ModuleType("skimage"); sys.modules["skimage.measure"] = m
    import ch05_hybridization as L
    m = inspect.getsource(L.kim_cuong_graphene)
    for a, b in (("[-.04, -.04, .50, 1.13]", "[-.04, -.12, .50, 1.13]"), ("[.44, -.12, .60, 1.30]", "[.44, -.20, .60, 1.30]"), ("fig.text(.23, .02", "fig.text(.23, .945"), ("fig.text(.74, .02", "fig.text(.74, .945"), ("ch1/figHybrid/kim", "kim")):
        assert m.count(a) == 1, a; m = m.replace(a, b)
    exec(m, L.__dict__); L.__dict__["kim_cuong_graphene"]()
if __name__=="__main__":
    kim_cuong_graphene()
    he_cau(); the_hieu_dung(); ban_kinh(); quay_theta(); goc_lien_ket()
