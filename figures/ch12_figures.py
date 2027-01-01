"""Hình chương 12 (Công nghệ lượng tử). Chạy: python3 ch12_figures.py [tên hàm...]"""
import sys
from math import comb
from figure_style import *
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, Ellipse, Arc, FancyBboxPatch
def mt(ax, p, q, c="k", lw=1.2, ms=8, st="-|>", **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=st, mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def trong(ax, x, y):
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")
def cong(ax, x, y, t, c=XANHN, r=.36):
    ax.add_patch(Rectangle((x-r, y-r), 2*r, 2*r, fc="#DCE9F2" if c == XANHN else c, ec="k", lw=.9, zorder=4)); ax.text(x, y, t, ha="center", va="center", zorder=5, fontsize=9)
def cnot(ax, x, y1, y2):
    ax.plot([x, x], [y1, y2-.24*np.sign(y1-y2)], color="k", lw=1, zorder=3); ax.plot([x], [y1], "o", color="k", ms=4.5, zorder=5); ax.add_patch(Circle((x, y2), .24, fc="w", ec="k", lw=1, zorder=4)); ax.plot([x-.24, x+.24], [y2, y2], "k", lw=1, zorder=5); ax.plot([x, x], [y2-.24, y2+.24], "k", lw=1, zorder=5)
def do(ax, x, y, r=.36):
    ax.add_patch(Rectangle((x-r, y-r), 2*r, 2*r, fc="#EEEEEE", ec="k", lw=.9, zorder=4)); ax.add_patch(Arc((x, y-.14), .46, .46, theta1=0, theta2=180, color="k", lw=.9, zorder=5)); mt(ax, (x, y-.14), (x+.17, y+.22), "k", .8, 5, zorder=6)
def figMachCong():
    f, (a, b) = plt.subplots(1, 2, figsize=(.88*RONG, .37*RONG), gridspec_kw=dict(width_ratios=[1, 1.5])); trong(a, (-1.45, 1.75), (-1.45, 1.55)); trong(b, (-1.3, 5.4), (-2.45, 2.0))
    a.add_patch(Circle((0, 0), 1, fc="#F4F8FB", ec="k", lw=1)); a.add_patch(Arc((0, 0), 2, .62, theta1=180, theta2=360, color=XAM, lw=.8)); a.add_patch(Arc((0, 0), 2, .62, theta1=0, theta2=180, color=XAM, lw=.8, ls=(0, (3, 2))))
    a.plot([-1.15*2**-.5, 1.3*2**-.5], [-1.15*2**-.5, 1.3*2**-.5], color="k", lw=.9, ls=(0, (4, 2))); mt(a, (0, 0), (0, 1), XANH, 1.6, 9); mt(a, (0, 0), (1, 0), DO, 1.6, 9)
    a.text(0, 1.1, r"$|0\rangle$", ha="center", va="bottom", color=XANH); a.text(1.08, 0, r"$|+\rangle$", ha="left", va="center", color=DO); a.plot([0], [-1], ".k", ms=5); a.text(0, -1.1, r"$|1\rangle$", ha="center", va="top")
    # đường đi thật của mũi trạng thái: quay góc p quanh trục (x+z)/sqrt2, phồng ra phía trước mặt cầu
    q = lambda p: ((1-np.cos(p))/2, (1+np.cos(p))/2-.31*np.sin(p)/2**.5); a.plot(*q(np.linspace(.12, np.pi-.32, 80)), color="k", lw=1.1, zorder=5); mt(a, q(np.pi-.34), q(np.pi-.12), "k", 1.1, 7, zorder=5)
    p = np.linspace(np.radians(200), np.radians(-110), 60); u, w = np.array([2**-.5]*2), np.array([-2**-.5, 2**-.5]); o = 1.12*u; X = o[0]+.15*np.cos(p)*w[0]+.06*np.sin(p)*u[0]; Y = o[1]+.15*np.cos(p)*w[1]+.06*np.sin(p)*u[1]; a.plot(X, Y, color="k", lw=.9); mt(a, (X[-2], Y[-2]), (X[-1], Y[-1]), "k", .9, 6)
    a.text(1.14, 1.08, r"$180°$", ha="left", va="center", fontsize=8); a.set_title("(a)", loc="left")
    for y, n in ((.8, 1), (-.8, 2)): b.plot([-.35, 3.6], [y, y], "k", lw=1, zorder=1); b.text(-.45, y, r"$|0\rangle$", ha="right", va="center"); b.text(-.1, y+.12, str(n), fontsize=7.5, ha="center", va="bottom", color="#555")
    cong(b, 1, .8, r"$\hat{H}$"); cnot(b, 2.5, .8, -.8); b.text(3.8, 0, r"$|\Phi^+\rangle$", ha="left", va="center"); b.annotate("", (3.68, .95), (3.68, -.95), arrowprops=dict(arrowstyle="-", lw=.8)); b.text(2.5, -1.35, "CNOT", ha="center", va="center", fontsize=8); b.text(1, -1.35, "Hadamard", ha="center", va="center", fontsize=8); b.set_title("(b)", loc="left"); luu(f, "ch1/figMachCong.pdf")
def figBB84():
    f, (a, b) = plt.subplots(1, 2, figsize=(.96*RONG, .385*RONG), gridspec_kw=dict(width_ratios=[1.5, 1])); trong(a, (-.9, 9.1), (-2.6, 3.1))
    for x, t, c in ((.3, "An", XANH), (7.9, "Bích", XANH)): a.add_patch(Rectangle((x-.95, -.65), 1.9, 1.3, fc="#DCE9F2", ec="k", lw=1)); a.text(x, 0, t, ha="center", va="center")
    a.add_patch(Rectangle((3.25, -.5), 1.7, 1.0, fc=DON, ec=DO, lw=1, ls=(0, (3, 2)))); a.text(4.1, 0, "Cao", ha="center", va="center", color="k")
    for p, q in ((1.25, 3.25), (4.95, 6.95)): mt(a, (p, 0), (q, 0), DO, 1.3, 8)
    a.text(4.1, -1.0, "kênh lượng tử", ha="center", va="center", fontsize=8, color=DO)
    a.plot([.3, .3, 7.9, 7.9], [.65, 1.55, 1.55, .65], color="k", lw=1); a.text(4.1, 2.02, "kênh cổ điển (công khai)", ha="center", va="center", fontsize=8)
    for k, (g, n) in enumerate(((90, "0"), (0, "1"), (-45, "0"), (45, "1"))):
        x = 1.0+2.05*k; q = np.radians(g); d = .42*np.array([np.cos(q), np.sin(q)]); mt(a, (x-d[0], -1.75-d[1]), (x+d[0], -1.75+d[1]), "k", 1.0, 6, "<|-|>"); a.text(x+.68, -1.75, n, ha="center", va="center", fontsize=8)
    a.text(2.3, -2.5, "cơ sở $+$", ha="center", va="center", fontsize=8); a.text(6.4, -2.5, r"cơ sở $\times$", ha="center", va="center", fontsize=8); a.set_title("(a)", loc="left")
    Q = np.linspace(1e-6, .28, 600); h = -Q*np.log2(Q)-(1-Q)*np.log2(1-Q); r = 1-2*h; b.plot(100*Q, np.maximum(r, 0), color=XANH); b.fill_between(100*Q, 0, np.maximum(r, 0), color=XANHN, alpha=.6, lw=0); b.plot([11.0], [0], "o", color=DO, ms=4.5, clip_on=False, zorder=6); b.text(11.6, .07, "11 %", color=DO, fontsize=8, ha="left"); b.plot([25], [0], "s", color="k", ms=4.5, clip_on=False, zorder=6); b.text(25, .07, "nghe lén\nmọi photon", fontsize=7.5, ha="center", va="bottom")
    b.set_xlim(0, 31); b.set_ylim(0, 1.02); b.set_xlabel("tỉ lệ sai $Q$ (%)"); b.set_ylabel("tỉ lệ khoá bí mật $r$"); b.set_yticks([0, .5, 1]); phay(b, "y"); b.set_xticks([0, 10, 20, 30]); b.set_title("(b)", loc="left"); luu(f, "ch1/figBB84.pdf")
def figVienTai():
    f, b = plt.subplots(figsize=(.76*RONG, .35*RONG)); trong(b, (-2.6, 9.4), (-2.75, 2.7)); Y = (1.6, .2, -1.2)
    b.add_patch(Rectangle((1.75, -.35), 4.7, 3.0, fc="#F6F1E6", ec="none", zorder=0)); b.text(6.3, 2.33, "An", ha="right", va="center", fontsize=8.5); b.text(8.9, -2.0, "Bích", ha="right", va="center", fontsize=8.5)
    b.plot([-.2, 4.94], [Y[0]]*2, "k", lw=1, zorder=1); b.plot([-.2, 4.94], [Y[1]]*2, "k", lw=1, zorder=1); b.plot([-.2, 8.6], [Y[2]]*2, "k", lw=1, zorder=1)
    b.text(-.35, Y[0], r"$a|0\rangle+b|1\rangle$", ha="right", va="center"); b.text(-.55, (Y[1]+Y[2])/2, r"$|\Phi^+\rangle$", ha="right", va="center"); b.annotate("", (-.35, Y[1]+.1), (-.35, Y[2]-.1), arrowprops=dict(arrowstyle="-", lw=.9))
    for y, n in zip(Y, "123"): b.text(.6, y+.1, n, fontsize=7.5, ha="center", va="bottom", color="#555")
    cnot(b, 2.5, Y[0], Y[1]); cong(b, 3.8, Y[0], r"$\hat{H}$"); do(b, 5.3, Y[0]); do(b, 5.3, Y[1]); cong(b, 6.9, Y[2], r"$\hat{X}$"); cong(b, 7.9, Y[2], r"$\hat{Z}$")
    for d in (-.05, .05): b.plot([5.66, 6.9+d, 6.9+d], [Y[1]+d, Y[1]+d, Y[2]+.36], color=DO, lw=.9, zorder=2); b.plot([5.66, 7.9+d, 7.9+d], [Y[0]+d, Y[0]+d, Y[2]+.36], color=DO, lw=.9, zorder=2)
    b.text(8.1, .75, "hai bit", ha="left", va="center", fontsize=8, color=DO); b.text(8.7, Y[2], r"$a|0\rangle+b|1\rangle$", ha="left", va="center"); b.set_xlim(-2.8, 11.0); mt(b, (-.2, -2.45), (8.6, -2.45), "#555", .8, 7); b.text(-.35, -2.45, "thời gian", ha="right", va="center", fontsize=8, color="#555"); luu(f, "ch1/figVienTai.pdf")
def figGrover():
    N, w = 8, 5; s = np.ones(N)/N**.5; p = s.copy(); A = [p.copy()]
    for _ in range(2): p[w] *= -1; p = 2*s*(s@p)-p; A.append(p.copy())
    f = plt.figure(figsize=(1.0*RONG, .42*RONG)); g = f.add_gridspec(1, 2, width_ratios=[1.75, 1], wspace=.12); gg = g[0].subgridspec(1, 3, wspace=.1); X = [f.add_subplot(gg[i]) for i in range(3)]
    for i, (a, v) in enumerate(zip(X, A)):
        a.axhline(0, color="k", lw=.7); a.axhline(1/8**.5, color="#555", lw=.8, ls=(0, (4, 2)), zorder=0); B = a.bar(range(8), v, .72, color=[DON if j == w else "#9DBFD6" for j in range(8)], edgecolor=[DO if j == w else XANH for j in range(8)], lw=.7); B[w].set_hatch("////"); a.set_ylim(-.3, 1.06); a.set_xticks([0, 7]); a.set_xticklabels(["000", "111"]); a.set_xlim(-.8, 7.8); a.set_yticks([0, .5, 1]); phay(a, "y"); a.set_title(["lúc đầu", "sau 1 bước", "sau 2 bước"][i], fontsize=8, loc="center")
        if i: a.set_yticklabels([])
    X[0].set_ylabel("biên độ"); X[0].text(-.02, 1.2, "(a)", transform=X[0].transAxes, ha="left", va="bottom", fontsize=9)
    b = f.add_subplot(g[1]); th = np.arcsin(8**-.5); k = np.linspace(0, 6, 300); b.plot(k, np.sin((2*k+1)*th)**2, color="#9DBFD6", lw=1); K = np.arange(7); b.plot(K, np.sin((2*K+1)*th)**2, "o", color=XANH, ms=4.5); b.set_xticks(range(7)); b.set_yticks([0, .5, 1]); phay(b, "y"); b.set_ylim(0, 1.06); b.set_xlabel("số bước $k$"); b.set_ylabel("xác suất"); b.text(-.02, 1.2, "(b)", transform=b.transAxes, ha="left", va="bottom", fontsize=9); luu(f, "ch1/figGrover.pdf")
def figSuaLoi():
    f, (a, b) = plt.subplots(1, 2, figsize=(.96*RONG, .43*RONG)); p = np.logspace(-3, 0, 300)
    a.plot(p, p, color="k", lw=1, ls=(0, (1.2, 1.2)))
    for n, c, l in ((3, XANH, "-"), (7, DO, (0, (5, 2))), (15, NAU, (0, (5, 1.5, 1, 1.5)))): a.plot(p, sum(comb(n, k)*p**k*(1-p)**(n-k) for k in range((n+1)//2, n+1)), color=c, ls=l, label=f"{n} qubit")
    a.plot([], [], color="k", lw=1, ls=(0, (1.2, 1.2)), label="không mã hoá"); a.set_xscale("log"); a.set_yscale("log"); a.set_ylim(1e-8, 1.5); a.set_xlim(1e-3, 1); a.legend(loc="lower center", bbox_to_anchor=(.46, 1.0), ncol=2, fontsize=7.2, handlelength=2, borderaxespad=.2, labelspacing=.3, columnspacing=.8); a.set_xlabel("lỗi của mỗi qubit $p$"); a.set_ylabel("lỗi logic $p_L$"); a.plot([.5], [.5], "ok", ms=4); a.text(-.3, 1.05, "(a)", transform=a.transAxes, fontsize=9)
    d = np.arange(3, 65, 2); e = .00143*2.14**(-(d-7)/2); b.plot(d, e, color=XANH, lw=1.2, ls=(0, (5, 2))); b.plot([7], [.00143], "o", color=DO, ms=5, zorder=5); b.set_yscale("log"); b.set_xlabel("khoảng cách mã $d$"); b.set_ylabel(r"lỗi mỗi chu kì $\varepsilon_d$"); b.set_xticks([7, 27, 51, 63]); b.set_xlim(0, 67); b.set_ylim(1e-13, 3e-2)
    for D, n in ((27, "1457"), (51, "5201")): v = .00143*2.14**(-(D-7)/2); b.plot([D], [v], "s", color=XANH, ms=4); b.text(D+2, v*2, f"{n} qubit", fontsize=7.5, ha="left", va="bottom") if D < 40 else b.text(D-2, v/2, f"{n} qubit", fontsize=7.5, ha="right", va="top")
    b.text(9.5, 2.2e-3, "101 qubit (đo được)", fontsize=7.5, va="bottom", ha="left", color=DO); b.text(-.3, 1.05, "(b)", transform=b.transAxes, fontsize=9); luu(f, "ch1/figSuaLoi.pdf")
def figRamsey():
    f, (a, b) = plt.subplots(1, 2, figsize=(1.0*RONG, .42*RONG)); x = np.linspace(-2*np.pi, 2*np.pi, 800); a.plot(x, .5+.5*np.cos(x), color=XANH, label="độc lập"); a.plot(x, .5+.5*np.cos(4*x), color=DO, ls=(0, (5, 2)), lw=1.2, label="4 nguyên tử vướng"); a.set_xticks([-2*np.pi, -np.pi, 0, np.pi, 2*np.pi]); a.set_xticklabels(["−2π", "−π", "0", "π", "2π"]); a.set_xlabel(r"độ lệch pha $\phi$"); a.set_ylabel("xác suất $P$"); a.set_yticks([0, .5, 1]); phay(a, "y"); a.set_ylim(-.02, 1.02); a.set_xlim(-2*np.pi, 2*np.pi)
    T = np.linspace(.004, 1.3, 600); N = 4; u = np.exp(T)/np.sqrt(N*T); v = np.exp(N*T)/(N*np.sqrt(T)); m = np.sqrt(2*np.e/N); b.plot(T, u/m, color=XANH); b.plot(T, v/m, color=DO, ls=(0, (5, 2)), lw=1.2); b.plot([.5], [1], "o", color=XANH, ms=4.5, zorder=5); b.plot([1/8], [1], "s", color=DO, ms=4.5, zorder=5); b.set_ylim(0, 4); b.set_xlim(0, 1.3); b.set_xlabel(r"thời gian tự do $T/\tau$"); b.set_ylabel("sai số (tương đối)"); b.set_xticks([0, .5, 1]); phay(b, "x"); b.set_yticks([0, 1, 2, 3, 4])
    for c, t in ((a, "(a)"), (b, "(b)")): c.text(-.02, 1.16, t, transform=c.transAxes, ha="left", va="bottom", fontsize=9)
    H, L = a.get_legend_handles_labels(); f.legend(H, L, loc="outside upper center", ncol=2, fontsize=8, handlelength=2) if f.get_constrained_layout() else a.legend(loc="lower left", bbox_to_anchor=(.12, 1.0), ncol=2, fontsize=7.5, borderaxespad=0); luu(f, "ch1/figRamsey.pdf")
H = [figMachCong, figBB84, figVienTai, figGrover, figSuaLoi, figRamsey]
if __name__ == "__main__":
    for h in H:
        if len(sys.argv) == 1 or h.__name__ in sys.argv[1:]: h()
