"""Hình chương 10 (Bảng tuần hoàn). Chạy: python3 ch10_figures.py [tên hàm...]"""
import sys
from figure_style import *
from matplotlib.patches import FancyArrowPatch
from ch05_hydrogen import R
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def trong(ax, x, y):
    ax.set_xlim(*x); ax.set_ylim(*y); ax.axis("off")
LOP = {1: "#A03070", 2: XANH, 3: "k", 4: DO, 5: LUC}
MM = 1/25.4
def figELevelInAtoms():
    fig, (A, B) = plt.subplots(1, 2, figsize=(106*MM, 58*MM), gridspec_kw=dict(width_ratios=[1.45, 1]))
    M = [(1, "s", 0, 1), (2, "s", 2.7, 1), (2, "p", 3.6, 3), (3, "s", 4.9, 1), (3, "p", 5.7, 3), (4, "s", 6.5, 1), (3, "d", 7.35, 5), (4, "p", 8.1, 3), (5, "s", 8.95, 1), (4, "d", 9.8, 5)]
    x0 = dict(s=.5, p=1.75, d=4.85); w = .62
    for n, l, y, k in M:
        for i in range(k):
            a = x0[l]+i*(w+.2); A.plot([a, a+w], [y, y], c=LOP[n], lw=2, solid_capstyle="butt")
        b = x0[l]+k*(w+.2)-.2
        if l == "p": A.text(b+.12, y, f"{n}{l}", ha="left", va="center", fontsize=8, color=LOP[n])
        else: A.text((x0[l]+b)/2, y+.14, f"{n}{l}", ha="center", va="bottom", fontsize=8, color=LOP[n])
    for n, y in ((1, 0), (2, 2.7), (3, 4.9), (4, 6.5), (5, 8.95)): A.text(.28, y, "KLMNO"[n-1], ha="right", va="center", fontsize=8.5, color=LOP[n])
    for y1, y2 in ((6.5, 7.35), (8.95, 9.8)):
        A.plot([1.25, 8.4], [y1, y1], c=XAM, lw=.7, ls=(0, (3, 2))); X = 7.9
        for a, b in ((y1, y2), (y2, y1)): mt(A, (X, (a+b)/2), (X, b), DO, .9, 5)
        A.text(8.6, y1-.02, r"$\Delta E_\mathrm{c}$", va="center", fontsize=8.5, color=DO)
    mt(A, (-.65, -.3), (-.65, 11.0), "k", .9, 7); A.text(-.45, 10.8, "$E$", va="center", fontsize=9); A.set_title("(a)", fontsize=8.5)
    trong(A, (-.8, 9.7), (-.5, 11.1))
    PL = [("s",), ("s", "p"), ("s", "p", "d"), ("s", "p", "d", "f"), ("s", "p", "d", "f"), ("s", "p", "d"), ("s", "p")]
    for i, r in enumerate(PL):
        for j, l in enumerate(r): B.text(j, -i, f"{i+1}{l}", ha="center", va="center", fontsize=8.5, bbox=dict(fc="w", ec="none", pad=.8), zorder=3)
    for t in range(1, 9):      # n+l = t: từ l lớn đến l nhỏ
        c = [(l, t-l) for l in range(4) if 1 <= t-l <= 7 and l < len(PL[t-l-1])]
        if not c: continue
        l1, n1 = c[-1]; l0, n0 = c[0]; mt(B, (l1+.42, -(n1-1)+.42), (l0-.5, -(n0-1)-.5), DO, .9, 7, zorder=1)
        B.text(l1+.5, -(n1-1)+.5, str(t), fontsize=7.5, color=DO, ha="left", va="bottom") 
    B.text(2.6, .75, "$n+l$", fontsize=8.5, color=DO, ha="left", va="center"); B.set_title("(b)", fontsize=8.5)
    trong(B, (-.75, 4.3), (-6.8, 1.1)); luu(fig, "ch1/figELevelInAtoms.pdf")
def figProbabilityFunction3d4f():
    fig, A = plt.subplots(1, 2, figsize=(108*MM, 43*MM))
    for ax, D, xm, ym, t in ((A[0], ((3, 2, "3d", DO, (0, (5, 2))), (4, 0, "4s", XANH, "-")), 40, .118, "(a)"), (A[1], ((4, 3, "4f", LUC, (0, (1.2, 1.2))), (5, 2, "5d", DO, (0, (5, 2))), (6, 0, "6s", XANH, "-")), 90, .078, "(b)")):
        r = np.linspace(0, xm, 1500)
        for n, l, ten, c, ls in D: ax.plot(r, (r*R(n, l, r))**2, c=c, ls=ls, label=ten)
        ax.set_xlim(0, xm); ax.set_ylim(0, ym); ax.set_yticks([]); ax.set_xlabel("$r/a_0$"); ax.legend(loc="upper right"); ax.set_title(t, fontsize=8.5)
    A[0].set_ylabel("$P(r)$"); A[0].annotate("", (.73, .0085), (.73, .036), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=1.1, shrinkA=0, shrinkB=0))
    luu(fig, "ch1/figProbabilityFunction3d4f.pdf")
def figAtomicRadiiPlot():
    """Bốn đại lượng theo Z, số liệu ở ch10_element_data.csv."""
    import csv
    D = {int(r["Z"]): r for r in csv.DictReader(l for l in open(Path(__file__).with_name("ch10_element_data.csv")) if l[0] != "#")}
    fig, X = plt.subplots(2, 2, figsize=(119*MM, 76*MM), sharex=True); KT = (2, 10, 18, 36, 54, 86); CK = [(1, 2), (3, 10), (11, 18), (19, 36), (37, 54), (55, 86), (87, 103)]
    for ax, k, yl, lim, nh, G in ((X[0, 0], "r", "bán kính (pm)", (0, 285), "(a)", (3, 11, 19, 37, 55, 87)), (X[0, 1], "I", "năng lượng ion hoá (eV)", (0, 32), "(b)", (2, 10, 18, 36, 54, 86)), (X[1, 0], "A", "ái lực điện tử (eV)", (-1.6, 4.4), "(c)", (9, 17, 35, 53, 79, 85)), (X[1, 1], "chi", r"độ âm điện $\chi$", (0, 4.7), "(d)", (9, 17, 35, 53, 79, 85))):
        for z in KT: ax.axvline(z, c="#C9C9C9", lw=.6, zorder=0)
        for a, b in CK:
            P_ = [(z, float(D[z][k].rstrip("*")), D[z][k].endswith("*")) for z in range(a, b+1) if D[z][k]]
            if P_: ax.plot([p[0] for p in P_], [p[1] for p in P_], c=XANH, lw=.8)
            do = [p for p in P_ if not p[2]]; uoc = [p for p in P_ if p[2]]
            ax.plot([p[0] for p in do], [p[1] for p in do], ls="", marker="o", ms=2, c=XANH); ax.plot([p[0] for p in uoc], [p[1] for p in uoc], ls="", marker="o", ms=2.4, mfc="w", mew=.6, c=XANH)
        for z in G:
            if D[z][k]: ax.annotate(D[z]["kh"], (z, float(D[z][k].rstrip("*"))), (3 if z == 2 else -3 if z == 79 else 0, 6.5 if z == 2 else 2.5), textcoords="offset points", ha="left" if z == 2 else "center", va="bottom", fontsize=7.5)
        if k == "A": ax.axhline(0, c="k", lw=.6)
        ax.set_xlim(0, 105); ax.set_ylim(*lim); ax.set_ylabel(yl, fontsize=8); ax.set_title(nh, fontsize=8.5, loc="left", x=0.0, pad=1)
    for ax in X[1]: ax.set_xlabel("nguyên tử số $Z$")
    X[1, 0].set_yticks([-1, 0, 1, 2, 3, 4], ["−1", "0", "1", "2", "3", "4"]); fig.align_ylabels(); luu(fig, "ch1/figAtomicRadiiPlot.pdf")
nam, ngay, gio, ph = 3.156e7, 86400, 3600, 60
T12 = {83: 2.01e19*nam, 84: 124*nam, 85: 8.1*gio, 86: 3.823*ngay, 87: 22*ph, 88: 1600*nam, 89: 21.772*nam, 90: 1.40e10*nam, 91: 3.27e4*nam, 92: 4.468e9*nam, 93: 2.14e6*nam, 94: 8.13e7*nam, 95: 7.35e3*nam, 96: 1.56e7*nam, 97: 1380*nam, 98: 900*nam, 99: 1.293*nam, 100: 100.5*ngay, 101: 51.6*ngay, 102: 58*ph, 103: 11*gio, 104: 48*ph, 105: 16*gio, 106: 14*ph, 107: 2.4*ph, 108: 16, 109: 4.5, 110: 12.7, 111: 1.7*ph, 112: 28, 113: 9.5, 114: 1.9, 115: .65, 116: .057, 117: .051, 118: 6.9e-4}
def figTuoiNguyenTo():
    fig, ax = plt.subplots(figsize=(86*MM, 58*MM)); Z = np.array(sorted(T12)); T = np.array([T12[z] for z in Z])
    ax.axhline(4.54e9*nam, c=NAU, lw=.9, ls=(0, (5, 2))); ax.text(118.6, 4.54e9*nam/4, "tuổi của Trái Đất", ha="right", va="top", fontsize=8, color=NAU)
    tn = Z <= 94; ax.semilogy(Z, T, c="#B8C4CC", lw=.8, zorder=1); ax.scatter(Z[tn], T[tn], s=15, c=XANH, zorder=3, label="nguyên tố có trong tự nhiên"); ax.scatter(Z[~tn], T[~tn], s=16, marker="s", fc="w", ec=DO, lw=1.0, zorder=3, label="nguyên tố nhân tạo")
    for z, s, dx, dy in ((83, "Bi", .8, 0), (87, "Fr", 0, -1), (90, "Th", 0, 1), (92, "U", 0, 1), (96, "Cm", .9, 0), (103, "Lr", 0, 1), (118, "Og", -1, 0)):
        ax.annotate(s, (z, T12[z]), (6*np.sign(dx) if dx else 0, 6*dy if dy else 0), textcoords="offset points", ha="left" if dx > 0 else "right" if dx else "center", va="center" if not dy else "bottom" if dy > 0 else "top", fontsize=8)
    ax.set_yticks([1e-3, 1, 3600, nam, 1e3*nam, 1e6*nam, 1e9*nam, 1e18*nam], ["1 ms", "1 s", "1 giờ", "1 năm", "$10^3$ năm", "$10^6$ năm", "$10^9$ năm", "$10^{18}$ năm"]); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlim(82, 119.5); ax.set_ylim(1e-6, 1e30); ax.set_xlabel("nguyên tử số $Z$"); ax.set_ylabel("chu kì bán rã"); ax.legend(loc="upper right", handletextpad=.3); luu(fig, "ch1/figTuoiNguyenTo.pdf")
if __name__ == "__main__":
    for t in sys.argv[1:] or ["figELevelInAtoms", "figProbabilityFunction3d4f", "figAtomicRadiiPlot", "figTuoiNguyenTo"]: globals()[t]()
