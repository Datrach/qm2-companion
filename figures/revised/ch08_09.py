"""Hình của chương 8, 9 vẽ mới hoặc vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
from figure_style import *
import figure_style
from pathlib import Path
figure_style.RA = figure_style.RA/"ch1"
from matplotlib.patches import FancyArrowPatch, Ellipse, Circle
MM = 1/25.4
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def trong(ax, x, y): ax.set_xlim(*x); ax.set_ylim(*y); ax.axis("off")
def vach(ax, x, y, w, c="k", lw=1.3): ax.plot([x, x+w], [y, y], c=c, lw=lw, solid_capstyle="butt")
def noi(ax, p, q): ax.plot([p[0], q[0]], [p[1], q[1]], c=XAM, lw=.5, ls=(0, (3, 2)))

def figTranhMuc():
    fig, ax = plt.subplots(figsize=(80*MM, 47*MM)); x = np.linspace(-6, 6, 400); E = .5*np.sqrt(x**2+4)
    ax.plot(x, x/2, c=XAM, lw=.9); ax.plot(x, -x/2, c=XAM, lw=.9)
    ax.plot(x, E, c=XANH, lw=1.7); ax.plot(x, -E, c=DO, lw=1.7)
    ax.annotate("", (0, 1), (0, -1), arrowprops=dict(arrowstyle="<->", lw=.9, shrinkA=0, shrinkB=0)); ax.text(.75, 0, r"$2|H'_{12}|$", va="center", fontsize=8)
    ax.text(-2.6, 2.1, r"$E^1_+$", color=XANH, ha="center"); ax.text(-2.6, -2.15, r"$E^1_-$", color=DO, ha="center", va="top")
    for X, Y, t in ((-6.15, 3.1, r"$\psi_2^0$"), (-6.15, -3.1, r"$\psi_1^0$"), (6.15, 3.1, r"$\psi_1^0$"), (6.15, -3.1, r"$\psi_2^0$")): ax.text(X, Y, t, ha="right" if X < 0 else "left", va="center")
    ax.set_xlim(-7.1, 7.1); ax.set_ylim(-3.7, 3.7); ax.set_xticks([-4, -2, 0, 2, 4]); ax.set_yticks([-2, 0, 2])
    ax.set_xlabel(r"$(H'_{11}-H'_{22})\,/\,|H'_{12}|$"); ax.set_ylabel(r"$E^1\,/\,|H'_{12}|$"); luu(fig, "figTranhMuc.pdf")

def figHeCoordinates():
    w, h = 84, 34; fig = plt.figure(figsize=(w*MM, h*MM)); ax = fig.add_axes([0, 0, 1, 1]); O, A, B = np.array([0, 0]), np.array([-.75, 1.2]), np.array([1.7, .75])
    mt(ax, O, A*.915, XANH); mt(ax, O, B*.935, XANH); mt(ax, A, A+(B-A)*.953, DO)
    ax.add_patch(Circle(O, .15, fc=DO, lw=0, zorder=5)); ax.text(0, -.012, "+2", color="w", ha="center", va="center", fontsize=6.5, zorder=6); ax.text(.0, -.22, "hạt nhân", ha="center", va="top")
    for P_, t, ha, dx in ((A, "điện tử 1", "right", -.22), (B, "điện tử 2", "left", .22)):
        ax.add_patch(Circle(P_, .115, fc=XANH, lw=0, zorder=5)); ax.text(*P_, "−", color="w", ha="center", va="center", fontsize=7, zorder=6); ax.text(P_[0]+dx, P_[1], t, ha=ha, va="center")
    ax.text(-.52, .5, r"$\mathbf{r}_1$", ha="right", color=XANH, fontsize=9.5); ax.text(1.0, .14, r"$\mathbf{r}_2$", color=XANH, fontsize=9.5); ax.text(.52, 1.06, r"$\mathbf{r}_{12}$", color=DO, fontsize=9.5)
    y0, y1 = -.52, 1.40; s = (y1-y0)*w/h; trong(ax, (.47-s/2, .47+s/2), (y0, y1)); luu(fig, "figHeCoordinates.pdf")

def figFineStructure():
    fig, ax = plt.subplots(figsize=(.693*RONG, .45*RONG))
    y3, y2 = 3.0, 0.0; vach(ax, 0, y3, 1.3); vach(ax, 0, y2, 1.3); ax.text(-.1, y3, "$n=3$", ha="right", va="center"); ax.text(-.1, y2, "$n=2$", ha="right", va="center")
    mt(ax, (.65, y3), (.65, y2+.02), DO, 1.1); ax.text(.75, 1.5, r"H$_\alpha$", color=DO)
    E3 = [(-20.13, "1/2", 3.0-.905, r"3s$_{1/2}$, 3p$_{1/2}$"), (-6.71, "3/2", 3.0-.32, r"3p$_{3/2}$, 3d$_{3/2}$"), (-2.24, "5/2", 3.0-.10, r"3d$_{5/2}$")]; E2 = [(-56.60, "1/2", -1.13, r"2s$_{1/2}$, 2p$_{1/2}$"), (-11.32, "3/2", -.23, r"2p$_{3/2}$")]
    for e, j, y, t in E3+E2:
        Y0 = y3 if y > 1.5 else y2; d = {"5/2": .05, "3/2": -.05 if y > 1 else 0}.get(j, 0)
        if e in (-2.24, -11.32): ax.plot([1.3, 7.3], [Y0, Y0], c=XAM, lw=.5, ls=(0, (3, 2)))
        noi(ax, (1.3, Y0), (2.2, y)); vach(ax, 2.2, y, 5.1, XANH); ax.text(7.4, y+d, t, va="center", fontsize=7.5); ax.text(11.3, y+d, so(e, 2), va="center", ha="right", fontsize=7.5)
    ax.text(11.3, 3.42, r"$E_\mathrm{fs}^1$ ($\mu$eV)", ha="right", fontsize=8); ax.text(.65, 3.42, "Bohr", ha="center"); ax.text(4.7, 3.42, "Cấu trúc tinh tế", ha="center")
    y = {"1/2": 2.095, "3/2": 2.68, "5/2": 2.90}; z = {"1/2": -1.13, "3/2": -.23}
    for i, (a, b, x) in enumerate((("1/2", "1/2", 2.7), ("3/2", "1/2", 3.5), ("5/2", "1/2", 4.3), ("1/2", "3/2", 5.1), ("3/2", "3/2", 5.9), ("5/2", "3/2", 6.7)), 1):
        cam = i == 3; mt(ax, (x, y[a]), (x, z[b]+.02), XAM if cam else DO, .9 if cam else 1.1, 7, ls=(0, (3, 2)) if cam else "-")
        ax.text(x, 1.1, str(i), ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="none", pad=1.2))
    ax.text(4.3, .72, "cấm", ha="center", va="center", fontsize=7.5, color=XAM, bbox=dict(fc="w", ec="none", pad=.8))
    ax.set_xlim(-1.1, 11.4); ax.set_ylim(-1.25, 3.65); ax.axis("off"); luu(fig, "figFineStructure.pdf")

def figEM():
    w, h = 76, 32; fig = plt.figure(figsize=(w*MM, h*MM)); ax = fig.add_axes([0, 0, 1, 1]); y = np.linspace(0, 4*np.pi, 400); ex = np.array([-.55, -.42]); s = .62
    mt(ax, (-.4, 0), (4*np.pi*s+.7, 0), "k", .8, 7); mt(ax, (0, -1.3), (0, 1.75), "k", .8, 7); mt(ax, -1.6*ex, 2.4*ex, "k", .8, 7)
    ax.text(4*np.pi*s+.72, -.12, "$y$", va="top", ha="right"); ax.text(.12, 1.68, "$z$", va="center"); ax.text(*(2.55*ex), "$x$", ha="right", va="center")
    ax.plot(y*s, 1.15*np.sin(y), c=XANH); q = np.outer(1.35*np.sin(y), ex); ax.plot(y*s+q[:, 0], q[:, 1], c=DO)
    for v in np.arange(.4, 12.4, .55): ax.plot([v*s]*2, [0, 1.15*np.sin(v)], c=XANH, lw=.45); g = 1.35*np.sin(v)*ex; ax.plot([v*s, v*s+g[0]], [0, g[1]], c=DO, lw=.45)
    ax.text(5*np.pi/2*s+.05, 1.24, r"$\mathcal{E}$", color=XANH, ha="center", math_fontfamily="stix", fontsize=10); ax.text(np.pi/2*s-.35, -.68, r"$\mathbf{B}$", color=DO, ha="left", va="top"); mt(ax, (4*np.pi*s-1.2, .95), (4*np.pi*s-.2, .95), "k", 1.1); ax.text(4*np.pi*s-.7, 1.05, r"$\mathbf{k}$", ha="center")
    trong(ax, (-1.85, 4*np.pi*s+.9), (-1.35, 1.9)); luu(fig, "figEM.pdf")

def figChan():
    """Lithium: 1s (zeta=2,69), 2s và 2p với Z hiệu dụng; 2s trực giao với 1s (Gram-Schmidt từ hàm Slater)."""
    r = np.linspace(0, 12, 3001); dr = r[1]-r[0]
    z1 = 2.69; R1 = 2*z1**1.5*np.exp(-z1*r)
    a = .63; f = r*np.exp(-a*r); c = np.sum(R1*f*r*r)*dr; R2 = f-c*R1; R2 /= np.sqrt(np.sum(R2**2*r*r)*dr)
    b = .51; Rp = r*np.exp(-b*r); Rp /= np.sqrt(np.sum(Rp**2*r*r)*dr)
    P1, P2, Pp = [(x*r)**2 for x in (R1, R2, Rp)]
    i = np.argmax(P2[:150]); nut = np.argmin(P2[i:400])+i; v = r < 1.5
    print("đỉnh trong 2s r=%.2f, nút r=%.2f, xác suất trong nút 2s %.4f, 2p %.4f; đỉnh ngoài %.2f, 2p %.2f" % (r[i], r[nut], np.sum(P2[:nut])*dr, np.sum(Pp[:nut])*dr, r[np.argmax(P2)], r[np.argmax(Pp)]))
    for q in (.3, .5, 1.): print(q, "2s/2p trong r<", np.sum(P2[r < q])*dr, np.sum(Pp[r < q])*dr)
    fig, ax = plt.subplots(figsize=(100*MM, 46*MM))
    ax.fill_between(r, P1*.15, color=XANHN, lw=0); ax.text(.78, .2, "1s", va="center", color=XAM)
    ax.plot(r, P2, c=XANH); ax.plot(r, Pp, c=DO)
    ax.text(3.9, .255, "2s", color=XANH, ha="left"); ax.text(6.0, .165, "2p", color=DO, ha="left")
    ax.annotate("phần của 2s ở bên trong lớp 1s", (r[i]+.02, P2[i]+.003), (.55, .325), fontsize=8, color=XANH, va="center", arrowprops=dict(relpos=(.03, 0), arrowstyle="-|>", color=XANH, lw=.8, shrinkB=1, mutation_scale=7))
    ax.set_xlim(0, 12); ax.set_ylim(0, .36); ax.set_xticks(range(0, 13, 2)); ax.set_yticks([0, .1, .2, .3]); phay(ax, "y"); ax.set_xlabel("$r/a_0$"); ax.set_ylabel("$P(r)\\,a_0$"); luu(fig, "figChan.pdf")

def figJJCoupling():
    fig, A = plt.subplots(1, 2, figsize=(92*MM, 50*MM))
    def vg(ax, a, b, ta, tb, ten, nh):
        a = np.array(a); b = np.array(b); J = a+b; ca, cb = XANH, DO
        ax.add_patch(Ellipse((0, a[1]), 2*abs(a[0]), .32*abs(a[0]), fill=False, ec=XAM, lw=.9))
        mt(ax, (0, 0), tuple(J), "k", 1.8, 10); mt(ax, (0, 0), tuple(a), ca, 1.4); mt(ax, tuple(a), tuple(J), cb, 1.4)
        ax.add_patch(FancyArrowPatch((-.28, a[1]-.153*abs(a[0])), (-.14, a[1]-.159*abs(a[0])), arrowstyle="-|>", mutation_scale=8, color=XAM, lw=.9))
        ax.text(-.12, J[1]+.02, r"$\mathbf{J}$", ha="right", va="center"); ax.text(a[0]*.5+.13, a[1]*.5-.1, ta, color=ca, va="center"); ax.text((a[0]+J[0])/2+.13, (a[1]+J[1])/2+.1, tb, color=cb, va="center")
        ax.set_title(ten, fontsize=8.5); ax.text(0, -.22, nh, ha="center", va="top", fontsize=8, linespacing=1.35)
        trong(ax, (-1.75, 1.75), (-1.0, 3.2)); ax.set_aspect("equal")
    vg(A[0], (1.05, 1.75), (-1.05, 1.25), r"$\mathbf{L}$", r"$\mathbf{S}$", "(a) kết cặp $LS$", "$\\mathbf{L}=\\mathbf{l}_1+\\mathbf{l}_2$,  $\\mathbf{S}=\\mathbf{s}_1+\\mathbf{s}_2$\n$\\mathbf{J}=\\mathbf{L}+\\mathbf{S}$")
    vg(A[1], (.95, 1.35), (-.95, 1.65), r"$\mathbf{j}_1$", r"$\mathbf{j}_2$", "(b) kết cặp $jj$", "$\\mathbf{j}_1=\\mathbf{l}_1+\\mathbf{s}_1$,  $\\mathbf{j}_2=\\mathbf{l}_2+\\mathbf{s}_2$\n$\\mathbf{J}=\\mathbf{j}_1+\\mathbf{j}_2$")
    luu(fig, "figJJCoupling.pdf")

def hop(ax, x, y, w, h, t, fc="none", ec="k", bo=1.2):
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle=f"round,pad=0,rounding_size={bo}", fc=fc, ec=ec, lw=.9)); ax.text(x, y, t, ha="center", va="center", fontsize=8, linespacing=1.15)
def figHFflow():
    """Toạ độ tính bằng mm."""
    W, H = 74, 65; fig = plt.figure(figsize=(W*MM, H*MM)); ax = fig.add_axes([0, 0, 1, 1]); xc, w = 31.5, 60; B = lambda s: r"\mathbf{%s}" % s
    Y = [61.6, 52.0, 42.2, 33.6, 24.0]; hh = [5.6, 8.2, 5.6, 5.6, 8.2]
    T = ["Chọn hàm cơ sở $\\phi_q$ (STO hoặc GTO)", "Tính $H_{pq}$, $S_{pq}$, $(pq|rs)$\nvà ma trận $%s$ sao cho $%s^\\dagger %s%s=%s$" % (B("X"), B("X"), B("S"), B("X"), B("I")), "Đoán ma trận mật độ $%s$ ban đầu" % B("P"),
         "$%s=%s+%s(%s)$,   $%s'=%s^\\dagger %s%s$" % (B("F"), B("H"), B("G"), B("P"), B("F"), B("X"), B("F"), B("X")), "Chéo hoá $%s'%s'=%s'\\epsilon$\nrồi $%s=%s%s'$ và tính $%s$ mới" % (B("F"), B("C"), B("C"), B("C"), B("X"), B("C"), B("P"))]
    for y, h, t in zip(Y, hh, T): hop(ax, xc, y, w, h, t)
    for k in range(4): mt(ax, (xc, Y[k]-hh[k]/2), (xc, Y[k+1]+hh[k+1]/2), "k", .9, 6)
    y, a, b = 12.8, 22, 5.0
    ax.add_patch(plt.Polygon([(xc-a, y), (xc, y+b), (xc+a, y), (xc, y-b)], fc="#FBF1EC", ec=NAU, lw=.9)); ax.text(xc, y, "$%s$ mới trùng\nvới $%s$ cũ?" % (B("P"), B("P")), ha="center", va="center", fontsize=7.5, linespacing=1.1)
    mt(ax, (xc, Y[-1]-hh[-1]/2), (xc, y+b), "k", .9, 5); mt(ax, (xc, y-b), (xc, 5.2), "k", .9, 5); ax.text(xc+1.2, 6.6, "có", va="center", fontsize=8)
    hop(ax, xc, 2.8, w, 4.8, "Năng lượng, hàm sóng, mật độ điện tử", fc="#EEF5F0", ec=LUC)
    X = 66; ax.plot([xc+a, X, X], [y, y, Y[3]], c="k", lw=.9); mt(ax, (X, Y[3]), (xc+w/2, Y[3]), "k", .9, 6); ax.text(59.8, y+.8, "không", ha="center", va="bottom", fontsize=8); ax.text(X+1, 23.5, "lặp", va="center", fontsize=8)
    trong(ax, (0, W), (0, H)); luu(fig, "figHFflow.pdf")
def figZeeman():
    fig, ax = plt.subplots(figsize=(.70*RONG, .47*RONG)); d = .36; L = 1.1
    ax.text(.7, 4.55, "$B=0$", ha="center"); ax.text(5.0, 4.55, r"$B\neq0$", ha="center"); C = {1: DO, 0: XANH, -1: "k"}
    for y0, l in ((3.4, 2), (.5, 1)):
        vach(ax, 0, y0, 1.4, lw=L); ax.text(-.1, y0, f"$l={l}$", ha="right", va="center")
        for m in range(-l, l+1): noi(ax, (1.4, y0), (2.4, y0+m*d)); vach(ax, 2.4, y0+m*d, 5.3, lw=L); ax.text(7.8, y0+m*d, f"$m_l={m}$", va="center", fontsize=7)
    mt(ax, (.7, 3.4), (.7, .5), "k", L, 7); ax.text(.82, 1.95, r"$\nu_0$")
    for q, xs in ((1, (2.8, 3.25, 3.7)), (0, (4.6, 5.05, 5.5)), (-1, (6.4, 6.85, 7.3))):
        for x, mf in zip(xs, (-1, 0, 1)): mt(ax, (x, 3.4+(mf+q)*d), (x, .5+mf*d), C[q], L, 7)
        t = {1: r"$\nu_0+\Delta\nu$", 0: r"$\nu_0$", -1: r"$\nu_0-\Delta\nu$"}[q]; ax.text(xs[1], -.33, t, ha="center", color=C[q], fontsize=7.5)
        ax.text(xs[1], -.80, r"$\Delta m_l=%s$" % {1: "-1", 0: "0", -1: "+1"}[q], ha="center", fontsize=7)
    ax.set_xlim(-1.0, 9.4); ax.set_ylim(-.95, 4.9); ax.axis("off"); luu(fig, "figZeeman.pdf")
for f in (figTranhMuc, figHeCoordinates, figFineStructure, figEM, figChan, figJJCoupling, figHFflow, figZeeman): f()
