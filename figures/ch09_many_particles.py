"""Hình chương 9 (Hệ nhiều hạt). Chạy: python3 ch09_many_particles.py [tên hàm...]"""
import sys
from figure_style import *
from matplotlib.patches import FancyArrowPatch, Rectangle, Polygon, Ellipse, FancyBboxPatch
MM = 1/25.4
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def trong(ax, x, y):
    ax.set_xlim(*x); ax.set_ylim(*y); ax.axis("off")
def figHaiHat():
    from matplotlib.colors import ListedColormap, BoundaryNorm
    fig, A = plt.subplots(1, 3, figsize=(108*MM, 42*MM), sharey=True); x = np.linspace(0, 1, 401); X, Y = np.meshgrid(x, x)
    f = lambda n, t: np.sqrt(2)*np.sin(n*np.pi*t)
    muc = np.array([0, .5, 1, 2, 3, 4, 5]); mau = ["#FFFFFF", "#D5E8F3", "#8FC0DE", "#1F6C9E", "#F2B8AE", "#C8402F"]      # mỗi khoảng giữa hai mức một màu
    cm, nr = ListedColormap(mau), BoundaryNorm(muc, 6)
    for ax, s, t in zip(A, (0, 1, -1), ("(a) phân biệt được", "(b) boson", "(c) fermion")):
        P = (f(1, X)*f(2, Y)+s*f(1, Y)*f(2, X))**2/(1+s*s)
        im = ax.contourf(X, Y, P, levels=muc, cmap=cm, norm=nr); ax.contour(X, Y, P, levels=muc[1:-1], colors="k", linewidths=.45)
        ax.plot([0, 1], [0, 1], c="k", lw=.8, ls=(0, (4, 2))); ax.set_aspect("equal"); ax.set_title(t, fontsize=8.5)
        ax.set_xticks([0, .5, 1], ["0", "0,5", "1"]); ax.set_yticks([0, .5, 1], ["0", "0,5", "1"]); ax.set_xlabel("$x_1/a$")
        for q in ax.spines.values(): q.set_visible(True)
    A[0].set_ylabel("$x_2/a$"); cb = fig.colorbar(im, ax=A, shrink=.9, pad=.02, spacing="uniform", ticks=muc); cb.ax.set_yticklabels(["0", "0,5", "1", "2", "3", "4", "5"]); cb.set_label(r"$|\psi(x_1,x_2)|^2a^2$", fontsize=8); cb.ax.tick_params(labelsize=7.5)
    luu(fig, "ch1/figHaiHat.pdf")
def figGtoSto():
    fig, ax = plt.subplots(figsize=(68*MM, 48*MM)); r = np.linspace(0, 4, 500)
    sto = np.exp(-r)/np.sqrt(np.pi); a = 8/(9*np.pi); g1 = (2*a/np.pi)**.75*np.exp(-a*r*r)
    al = [2.22766, .405771, .109818]; c = [.154329, .535328, .444635]; g3 = sum(k*(2*b/np.pi)**.75*np.exp(-b*r*r) for k, b in zip(c, al))
    ax.plot(r, sto, c=XANH, label="STO"); ax.plot(r, g1, c=DO, ls=(0, (5, 2)), label="một GTO"); ax.plot(r, g3, c=LUC, ls=(0, (1.2, 1.2)), label="tổng ba GTO")
    ax.set_xlim(0, 4); ax.set_ylim(0, .6); phay(ax); ax.set_xlabel("$r/a_0$"); ax.set_ylabel(r"$\psi_{100}\,a_0^{3/2}$"); ax.legend(loc="upper right")
    ax.annotate("đỉnh nhọn\ntại hạt nhân", (.02, .55), (.75, .5), fontsize=8, color=XANH, va="center", arrowprops=dict(arrowstyle="-", color=XANH, lw=.6))
    luu(fig, "ch1/figGtoSto.pdf")
def hop(ax, x, y, w, h, t, fc="#F4F7FA", ec=XANH, bo=.08, fs=8):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle=f"round,pad=0,rounding_size={bo}", fc=fc, ec=ec, lw=.9)); ax.text(x, y, t, ha="center", va="center", fontsize=fs, linespacing=1.25)
def figHFflow():
    """Toạ độ tính bằng mm."""
    fig = plt.figure(figsize=(74*MM, 77*MM)); ax = fig.add_axes([0, 0, 1, 1]); xc, w, h, bk = 31.5, 60, 8.6, 1.2
    Y = [72, 60.4, 48.8, 37.2, 25.6]
    T = ["Chọn hàm cơ sở $\\phi_q$ (STO hoặc GTO)", "Tính $H_{pq}$, $S_{pq}$, $(pq|rs)$\nvà ma trận $X$ sao cho $X^\\dagger SX=I$", "Đoán ma trận mật độ $P$ ban đầu", "$F=H+G(P)$,   $F'=X^\\dagger FX$", "Chéo hoá $F'C'=C'\\epsilon$\nrồi $C=XC'$ và tính $P$ mới"]
    for y, t in zip(Y, T): hop(ax, xc, y, w, h, t, fc="none", bo=bk)
    for a, b in zip(Y[:-1], Y[1:]): mt(ax, (xc, a-h/2), (xc, b+h/2), "k", .9, 6)
    y, a, b = 13.6, 19, 5.6
    ax.add_patch(Polygon([(xc-a, y), (xc, y+b), (xc+a, y), (xc, y-b)], fc="#FBF1EC", ec=NAU, lw=.9)); ax.text(xc, y, "$P$ mới trùng\nvới $P$ cũ?", ha="center", va="center", fontsize=7.5, linespacing=1.15)
    mt(ax, (xc, Y[-1]-h/2), (xc, y+b), "k", .9, 5); mt(ax, (xc, y-b), (xc, 5.4), "k", .9, 5); ax.text(xc+1.2, 6.9, "có", va="center", fontsize=8)
    hop(ax, xc, 2.9, w, 5, "Năng lượng, hàm sóng, mật độ điện tử", fc="#EEF5F0", ec=LUC, bo=bk)
    X = 69; ax.plot([xc+a, X, X], [y, y, Y[3]], c="k", lw=.9); mt(ax, (X, Y[3]), (xc+w/2, Y[3]), "k", .9, 6); ax.text(59, y+.8, "không", ha="center", va="bottom", fontsize=8); ax.text(X+1, 25, "lặp", rotation=90, va="center", fontsize=8)
    trong(ax, (0, 74), (0, 77)); luu(fig, "ch1/figHFflow.pdf")
def o(ax, x, y, k="", s=.34, c="k"):
    """ô orbital: k gồm 'u' và 'd'"""
    ax.add_patch(Rectangle((x-s/2, y-s/2), s, s, fill=False, ec=c, lw=.8)); n = len(k)
    for i, q in enumerate(k):
        xx = x+(0 if n == 1 else (-.075 if i == 0 else .075)); L = .23
        mt(ax, (xx, y-(L/2 if q == "u" else -L/2)), (xx, y+(L/2 if q == "u" else -L/2)), XANH if q == "u" else DO, 1.0, 6)
def figHeExcited():
    fig = plt.figure(figsize=(86*MM, 35*MM)); ax = fig.add_axes([0, 0, 1, 1]); k = .19
    K = [("ud", ""), ("u", "u"), ("u", "d"), ("d", "u"), ("d", "d")]; X = [22, 40, 52, 64, 76]
    def oo(x, y, q):
        s = 7; ax.add_patch(Rectangle((x-s/2, y-s/2), s, s, fill=False, ec="k", lw=.8))
        for i, c in enumerate(q):
            xx = x+(0 if len(q) == 1 else (-1.5 if i == 0 else 1.5)); d = 2.5 if c == "u" else -2.5
            mt(ax, (xx, y-d), (xx, y+d), XANH if c == "u" else DO, 1.0, 6)
    for x, (a, b) in zip(X, K): oo(x, 13.5, a); oo(x, 29.5, b)
    ax.text(16.5, 13.5, "1s", ha="right", va="center"); ax.text(16.5, 29.5, "2s", ha="right", va="center")
    ax.text(X[0], 8.6, r"1s$^2$", ha="center", va="top")
    for x, t in zip(X[1:], ("$D_1$", "$D_2$", "$D_3$", "$D_4$")): ax.text(x, 8.6, t, ha="center", va="top", fontsize=8)
    ax.plot([X[1]-3.5, X[-1]+3.5], [4.4]*2, c=XAM, lw=.7); ax.text(np.mean(X[1:]), 3.8, r"1s$^1$2s$^1$", ha="center", va="top")
    mt(ax, (8.5, 9), (8.5, 34), "k", .8); ax.text(6.8, 21.5, "năng lượng", rotation=90, ha="right", va="center", fontsize=8)
    trong(ax, (0, 86), (0, 35)); luu(fig, "ch1/figHeExcited.pdf")
def figHeHund():
    fig, ax = plt.subplots(figsize=(78*MM, 50*MM))
    def m(x, y, c, w=.9): ax.plot([x-w/2, x+w/2], [y, y], c=c, lw=1.8, solid_capstyle="butt")
    m(0, 1.0, XANH); m(0, 1.5, DO); m(2.2, 1.0, XANH); m(2.2, .8, DO); m(2.2, 3.6, DO); m(4.4, 2.9, DO)
    ax.plot([.45, 1.75], [1.0, 1.0], c=XANH, lw=.7, ls=(0, (3, 2)))
    for a, b in (((.45, 1.5), (1.75, .8)), ((.45, 1.5), (1.75, 3.6)), ((2.65, 3.6), (3.95, 2.9)), ((2.65, .8), (3.95, 2.9))): ax.plot(*zip(a, b), c=DO, lw=.7, ls=(0, (3, 2)))
    ax.text(-.55, .97, r"$^3$D", ha="right", va="center", color=XANH); ax.text(-.55, 1.53, r"$^1$D", ha="right", va="center", color=DO); ax.text(4.95, 2.9, r"$^1$D", ha="left", va="center", color=DO)
    ax.text(2.2, 1.07, r"$^3$D", ha="center", va="bottom", color=XANH); ax.text(2.2, .7, "$^1$D  (3d 75 %, 3p$^2$ 25 %)", ha="center", va="top", color=DO, fontsize=8); ax.text(2.2, 3.68, "$^1$D  (3d 25 %, 3p$^2$ 75 %)", ha="center", va="bottom", color=DO, fontsize=8)
    for x, t in ((0, r"3s$^1$3d$^1$"), (2.2, "có tương tác\ncấu hình"), (4.4, r"3p$^2$")): ax.text(x, .02, t, ha="center", va="top", fontsize=8)
    mt(ax, (-1.5, .3), (-1.5, 4.0), "k", .8); ax.text(-1.6, 2.1, "năng lượng", rotation=90, ha="right", va="center", fontsize=8)
    trong(ax, (-1.95, 5.5), (-.65, 4.05)); luu(fig, "ch1/figHeHund.pdf")
def figJJCoupling():
    fig, A = plt.subplots(1, 2, figsize=(92*MM, 53*MM))
    def vg(ax, a, b, ca, cb, ta, tb, ten, nh):
        a = np.array(a); b = np.array(b); J = a+b
        mt(ax, (0, 0), tuple(J), "k", 1.8, 10); mt(ax, (0, 0), tuple(a), ca, 1.4); mt(ax, tuple(a), tuple(J), cb, 1.4)
        ax.add_patch(Ellipse((0, a[1]), 2*abs(a[0]), .32*abs(a[0]), fill=False, ec=XAM, lw=.7, ls=(0, (4, 2))))
        ax.add_patch(FancyArrowPatch((-.06, a[1]+.16*abs(a[0])), (-.2, a[1]+.155*abs(a[0])), arrowstyle="-|>", mutation_scale=7, color=XAM, lw=.7))
        ax.text(-.12, J[1]+.02, r"$\mathbf{J}$", ha="right", va="center"); ax.text(a[0]*.5+(.13 if a[0] > 0 else -.13), a[1]*.5-.1, ta, color=ca, ha="left" if a[0] > 0 else "right", va="center"); ax.text((a[0]+J[0])/2+(.13 if a[0] > 0 else -.13), (a[1]+J[1])/2+.1, tb, color=cb, ha="left" if a[0] > 0 else "right", va="center")
        ax.set_title(ten, fontsize=8.5); ax.text(0, -.32, nh, ha="center", va="top", fontsize=8, linespacing=1.35)
        trong(ax, (-1.75, 1.75), (-1.1, 3.35)); ax.set_aspect("equal")
    vg(A[0], (1.05, 1.75), (-1.05, 1.25), XANH, DO, r"$\mathbf{L}$", r"$\mathbf{S}$", "(a) kết cặp $LS$", "$\\mathbf{L}=\\mathbf{l}_1+\\mathbf{l}_2$,  $\\mathbf{S}=\\mathbf{s}_1+\\mathbf{s}_2$\n$\\mathbf{J}=\\mathbf{L}+\\mathbf{S}$")
    vg(A[1], (.95, 1.35), (-.95, 1.65), LUC, NAU, r"$\mathbf{j}_1$", r"$\mathbf{j}_2$", "(b) kết cặp $jj$", "$\\mathbf{j}_1=\\mathbf{l}_1+\\mathbf{s}_1$,  $\\mathbf{j}_2=\\mathbf{l}_2+\\mathbf{s}_2$\n$\\mathbf{J}=\\mathbf{j}_1+\\mathbf{j}_2$")
    luu(fig, "ch1/figJJCoupling.pdf")
def figAufbauPrinciple():
    fig, ax = plt.subplots(figsize=(94*MM, 37*MM))
    K = [("H", 1, "u", "", ["", "", ""], 1.5), ("He", 2, "ud", "", ["", "", ""], 1.8), ("C", 6, "ud", "ud", ["u", "u", ""], 1.8), ("O", 8, "ud", "ud", ["ud", "u", "u"], 1.8)]
    for i, (t, z, a, b, p, yp) in enumerate(K):
        x = i*2.0; y2 = 1.5 if i == 0 else 1.25
        o(ax, x, 0, a, .36); o(ax, x, y2, b, .36)
        for j, q in enumerate(p): o(ax, x+.52+.36*j, yp, q, .36)
        ax.text(x+.5, -.45, f"{t} ($Z={z}$)", ha="center", va="top")
    ax.text(-.27, 0, "1s", ha="right", va="center", fontsize=8); ax.text(-.27, 1.5, "2s", ha="right", va="center", fontsize=8); ax.text(.88, 1.74, "2p", ha="center", va="bottom", fontsize=8)
    ax.text(2.0, .98, "2s", ha="center", va="top", fontsize=8); ax.text(2.88, 2.04, "2p", ha="center", va="bottom", fontsize=8)
    mt(ax, (-.75, -.2), (-.75, 2.2), "k", .8); ax.text(-.85, 1.0, "năng lượng", rotation=90, ha="right", va="center", fontsize=8)
    trong(ax, (-1.15, 7.5), (-.85, 2.4)); ax.set_aspect("equal"); luu(fig, "ch1/figAufbauPrinciple.pdf")
def figHeMuc():
    fig, ax = plt.subplots(figsize=(76*MM, 57*MM))
    E = lambda e: 0 if e == 0 else 1+(e-19.5)*1.55
    def m(x, e, c): ax.plot([x-.42, x+.42], [E(e)]*2, c=c, lw=1.8, solid_capstyle="butt")
    m(0, 0, XANH); m(0, 20.616, XANH); m(1.4, 21.218, XANH); m(3.15, 19.820, DO); m(4.6, 20.964, DO)
    ax.text(-.5, 0, r"1$\,^1$S", ha="right", va="center"); ax.text(-.5, E(20.616), r"2$\,^1$S", ha="right", va="center"); ax.text(2.66, E(19.82), r"2$\,^3$S", ha="right", va="center")
    ax.text(1.4, E(21.218)+.08, "2$\\,^1$P\n21,22 eV", ha="center", va="bottom", fontsize=8); ax.text(4.6, E(20.964)+.08, "2$\\,^3$P\n20,96 eV", ha="center", va="bottom", fontsize=8)
    ax.text(0, E(20.616)+.08, "20,62 eV\n20 ms", ha="center", va="bottom", fontsize=7.5); ax.text(3.15, E(19.82)+.08, "19,82 eV\n7870 s", ha="center", va="bottom", fontsize=7.5)
    ax.text(-.02, -.1, "0", ha="center", va="top", fontsize=7.5)
    mt(ax, (1.4, E(21.218)), (.3, .03), XANH, .9, 7); ax.text(1.12, 1.75, "0,56 ns", ha="left", va="center", fontsize=7.5, color=XANH)
    ax.plot([2.95, .45], [E(19.82)-.03, .03], c=DO, lw=.9, ls=(0, (3, 2))); ax.text(2.1, .62, "bị cấm", ha="left", va="center", fontsize=7.5, color=DO)
    ax.text(.7, 5.1, "parahelium, $S=0$", ha="center", color=XANH); ax.text(3.95, 5.1, "orthohelium, $S=1$", ha="center", color=DO)
    ax.plot([-1.6, -1.6], [0, .45], c="k", lw=.8); mt(ax, (-1.6, .6), (-1.6, 4.6), "k", .8)
    for y in (.45, .6): ax.plot([-1.7, -1.5], [y-.05, y+.05], c="k", lw=.8)
    ax.text(-1.75, 2.4, "năng lượng", rotation=90, ha="right", va="center", fontsize=8)
    trong(ax, (-2.1, 5.35), (-.45, 5.4)); luu(fig, "ch1/figHeMuc.pdf")
def figHangPho():
    fig, A = plt.subplots(1, 2, figsize=(100*MM, 55*MM)); k = 3.6/4.19
    for ax, t, D, S, J in ((A[0], r"(a) carbon, 2p$^2$", 1.264, 2.684, (("0", "0"), ("1", "2,0"), ("2", "5,4 meV"))), (A[1], r"(b) oxygen, 2p$^4$", 1.967, 4.190, (("2", "0"), ("1", "19,6"), ("0", "28,1 meV")))):
        for y, n in ((0, r"$^3$P"), (D*k, r"$^1$D$_2$"), (S*k, r"$^1$S$_0$")):
            ax.plot([0, 1], [y, y], c=XANH, lw=1.8, solid_capstyle="butt"); ax.text(-.08, y, n, ha="right", va="center")
        ax.text(1.08, D*k, so(D, 2)+" eV", va="center", fontsize=8); ax.text(1.08, S*k, so(S, 2)+" eV", va="center", fontsize=8)
        for j, (q, e) in enumerate(J):
            y = -.3+.3*j; ax.plot([1, 1.25], [0, y], c=XAM, lw=.5, ls=(0, (2, 1.5))); ax.plot([1.25, 1.7], [y, y], c=XANH, lw=1.2); ax.text(1.77, y, f"$J={q}$", va="center", fontsize=7.5); ax.text(2.42, y, e, va="center", fontsize=7.5)
        ax.set_title(t, fontsize=8.5); trong(ax, (-.55, 3.25), (-.5, 3.8))
    ax = A[1]; mt(ax, (.3, 4.19*k), (.3, 1.967*k+.02), "#2E8B3D", 1.3); ax.text(.42, 3.05*k, "557,7 nm\n(lục)", va="center", fontsize=7.5, color="#1E643C")
    mt(ax, (.3, 1.967*k), (.3, .02), DO, 1.3); ax.text(.42, 1.0*k, "630,0 nm\n(đỏ)", va="center", fontsize=7.5, color=DO)
    luu(fig, "ch1/figHangPho.pdf")
if __name__ == "__main__":
    F = sys.argv[1:] or [k for k in dir() if k.startswith("fig") and callable(globals()[k])]
    for k in F: globals()[k]()
