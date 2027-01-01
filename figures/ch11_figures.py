"""Hình chương 11 (Vướng lượng tử). Chạy: python3 ch11_figures.py [tên hàm...]"""
import sys
from figure_style import *
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, Polygon, Wedge, Arc
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def trong(ax, x, y):
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")
def figTensor():
    """Bốn tổ hợp của hai spin: (a) cơ sở và hệ số của trạng thái tích, (b) một trạng thái tích, (c) trạng thái bội đơn. Diện tích ô màu tỉ lệ với xác suất."""
    f, A = plt.subplots(1, 3, figsize=(RONG, .37*RONG)); M = "↑↓"
    def spin(ax, x, y, len_, c): s = .2*len_; mt(ax, (x, y-s), (x, y+s), c, 1.3, 7)
    def khung(ax, t):
        trong(ax, (-.62, 2.05), (-.12, 2.72)); ax.text(-.6, 2.62, t, ha="left", va="center", fontsize=9)
        for i in (0, 1, 2): ax.plot([0, 2], [i, i], c=XAM, lw=.6, zorder=1); ax.plot([i, i], [0, 2], c=XAM, lw=.6, zorder=1)
        for i in (0, 1): spin(ax, -.2, 1.5-i, 1-2*i, XANH); spin(ax, .5+i, 2.25, 1-2*i, DO)
        ax.text(-.5, 1, "hạt 1", rotation=90, ha="center", va="center", color=XANH, fontsize=7.5); ax.text(1, 2.62, "hạt 2", ha="center", va="center", color=DO, fontsize=7.5)
    khung(A[0], "(a)"); H = (("a_1a_2", "a_1b_2"), ("b_1a_2", "b_1b_2"))
    for i in (0, 1):
        for j in (0, 1): x, y = .5+j, 1.64-i; spin(A[0], x-.14, y, 1-2*i, XANH); spin(A[0], x+.14, y, 1-2*j, DO); A[0].text(x, 1.22-i, f"${H[i][j]}$", ha="center", va="center", fontsize=8.5)
    for ax, t, P in ((A[1], "(b)", ((.42, .28), (.18, .12))), (A[2], "(c)", ((0, .5), (.5, 0)))):
        khung(ax, t)
        for i in (0, 1):
            for j in (0, 1):
                p = P[i][j]; h = .94*np.sqrt(p/.5)
                if p: ax.add_patch(Rectangle((.5+j-h/2, 1.5-i-h/2), h, h, fc=XANHN, ec=XANH, lw=.8, zorder=2))
                ax.text(.5+j, 1.5-i, so(p, 2) if 0 < p < .5 else so(p, 1) if p else "0", ha="center", va="center", fontsize=7.5, zorder=3)
    luu(f, "ch1/figTensor.pdf")
def figEPR():
    f, b = plt.subplots(figsize=(.92*RONG, .27*RONG)); trong(b, (-6.6, 9.2), (-1.95, 2.35))
    b.add_patch(Circle((0, 0), .55, fc="#F3E6C8", ec="k", lw=1)); b.text(0, 0, "S", ha="center", va="center")
    for s, K, h, v, c in ((-1, "II", "b", 2, DO), (1, "I", "a", 1, XANH)):
        b.plot([s*.55, s*4.2], [0, 0], color=c, lw=1.2); mt(b, (s*1.9, 0), (s*2.5, 0), c); b.text(s*2.2, .35, rf"$\nu_{v}$", ha="center", va="bottom", color=c)
        b.add_patch(Rectangle((s*4.5-.32, -.85), .64, 1.7, fc="#DCE9F2", ec="k", lw=1)); b.plot([s*4.5-.32, s*4.5+.32], [.85, -.85], color="k", lw=.8)
        b.text(s*4.5, 1.05, rf"$\mathbf{{{K}}}$", ha="center", va="bottom"); b.text(s*4.5, -1.05, rf"$\mathbf{{{h}}}$", ha="center", va="top")
        for u, t in ((1, "$+$"), (-1, "$-$")): mt(b, (s*4.82, 0), (s*5.75, u*.85), c, 1.1, 7); b.text(s*6.05, u*1.0, t, ha="center", va="center")
    o = (7.5, -.35); mt(b, o, (8.8, -.35), "k", .9, 7); mt(b, o, (7.5, .95), "k", .9, 7); b.add_patch(Circle(o, .16, fc="w", ec="k", lw=.8, zorder=4)); b.plot([o[0]], [o[1]], ".k", ms=2.5, zorder=5)
    b.text(8.95, -.35, "$z$", va="center"); b.text(7.5, 1.05, "$x$", ha="center", va="bottom"); b.text(7.2, -.65, "$y$", ha="center", va="center"); luu(f, "ch1/figEPR.pdf")  # x lên, z sang phải nên y hướng ra ngoài trang (hệ thuận)
def figBell():
    f, (a, b) = plt.subplots(1, 2, figsize=(.95*RONG, .42*RONG), gridspec_kw=dict(width_ratios=[1, 1.75])); trong(a, (-.12, 1.3), (-.12, 1.25))
    for k, (t, c) in enumerate((("a", XANH), ("b", DO), ("a'", XANH), ("b'", DO))):
        g = np.radians(90-22.5*k); mt(a, (0, 0), (np.cos(g), np.sin(g)), c, 1.3, 8); a.text(1.13*np.cos(g), 1.13*np.sin(g), rf"$\mathbf{{{t[0]}}}{t[1:]}$", ha="center", va="center", color=c, fontsize=9)
        if k: a.add_patch(Arc((0, 0), .9, .9, theta1=90-22.5*k, theta2=90-22.5*(k-1), color=XAM, lw=.8)); q = np.radians(90-22.5*(k-.5)); a.text(.55*np.cos(q), .55*np.sin(q), r"$\theta$", ha="center", va="center", fontsize=8, color="k")
    a.set_title("(a)", loc="left"); t = np.linspace(-90, 90, 721); S = 3*np.cos(2*np.radians(t))-np.cos(6*np.radians(t)); R2 = 2*2**.5
    for s in (1, -1):
        b.axhline(s*2, color="k", lw=.8, ls=(0, (4, 2))); b.fill_between(t, 2, S, where=s*S > 2, color="none") if False else None
        b.fill_between(t, s*2, S, where=s*S >= 2, facecolor=DON, edgecolor=DO, hatch="////", lw=0)
    b.plot(t, S, color=DO, lw=1.6); b.set_xlim(-90, 90); b.set_ylim(-3.2, 3.2); b.set_xticks([-67.5, -22.5, 22.5, 67.5]); b.set_xticklabels(["−67,5°", "−22,5°", "22,5°", "67,5°"]); b.set_yticks([-R2, -2, 0, 2, R2]); b.set_yticklabels([r"$-2\sqrt{2}$", "−2", "0", "2", r"$2\sqrt{2}$"])
    b.set_xlabel(r"$\theta$"); b.set_ylabel("$S$", rotation=0, labelpad=4); b.set_title("(b)", loc="left"); luu(f, "ch1/figBell.pdf")
def figMZi():
    # Hai giao thoa kế vuông cạnh a. Nhánh c (qua E) là nhánh truyền qua ở BS1 và BS3, đúng với trạng thái (|c>+i|n>)/sqrt2.
    # e+ bay vào từ trái: D1 (phải) sáng, D2 (trên) tối. e- bay vào từ dưới: D3 (trên) sáng, D4 (phải) tối.
    f, b = plt.subplots(figsize=(.5*RONG, .5*RONG)); trong(b, (-2.35, 8.95), (-4.6, 6.7)); A = 4.2
    def guong(x, y, t, bs, dx, dy):
        c = np.array([(-.62, -.62), (.62, .62)]); n = np.array([-.09, .09]) if bs else np.array([-.12, .12]); P = [c[0]+n, c[1]+n, c[1]-n, c[0]-n]
        b.add_patch(Polygon([(x+p[0], y+p[1]) for p in P], fc="#DCE9F2" if bs else "#9A9A9A", ec="k", lw=.8, zorder=4)); b.text(x+dx, y+dy, t, ha="center", va="center", fontsize=7.5)
    def dau(x, y, g, t, dx, dy, sang): b.add_patch(Wedge((x, y), .42, g-90, g+90, fc="w" if sang else "#444", ec="k", lw=.8, zorder=4)); b.text(x+dx, y+dy, t, ha="center", va="center", fontsize=7.5)
    ne = (0, (4, 1.8)); S = ((0, 0, XANH, "-"), (2, -2, DO, ne)); h = .34
    for k, (x, y, c, ls) in enumerate(S):
        q = [((x-1.4, y), (x, y))] if k == 0 else [((x, y-1.4), (x, y))]
        q += [((x, y), (x+A, y)), ((x+A, y), (x+A, y+A)), ((x, y), (x, y+A)), ((x+A, y+A), (x+A+1.2, y+A)), ((x+A, y+A), (x+A, y+A+1.2))]
        q += [((x, y+A), (x+A, y+A))] if k == 0 else [((x, y+A), (A-h, y+A)), ((A+h, y+A), (x+A, y+A))]
        for u, v in q: b.plot([u[0], v[0]], [u[1], v[1]], color=c, lw=1.2, ls=ls, zorder=2)
    b.add_patch(Arc((A, A-2), 2*h, 2*h, theta1=0, theta2=180, color=DO, lw=1.2, zorder=3))  # hai đường đi qua nhau ở hai độ cao khác nhau
    b.add_patch(Rectangle((-2.05, -.32), .65, .64, fc="#444", ec="none")); b.text(-1.7, .45, r"$e^+$", ha="center", va="bottom", color=XANH)
    b.add_patch(Rectangle((1.68, -4.05), .64, .65, fc="#444", ec="none")); b.text(2.55, -3.75, r"$e^-$", ha="left", va="center", color=DO)
    guong(0, 0, "BS1", 1, .35, -.95); guong(A, A, "BS2", 1, -1.05, .62); guong(0, A, "M1", 0, -.95, .3); guong(A, 0, "M2", 0, 1.0, -.45)
    guong(2, -2, "BS3", 1, -1.15, -.2); guong(2+A, A-2, "BS4", 1, -.95, -1.15); guong(2, A-2, "M3", 0, -1.0, .3); guong(2+A, -2, "M4", 0, .95, -.5)
    dau(A+1.2, A, 0, "D1", .95, 0, 1); dau(A, A+1.2, 90, "D2", -.95, .15, 0); dau(2+A, A-.8, 90, "D3", .95, .15, 1); dau(3.2+A, A-2, 0, "D4", .95, 0, 0)
    g = np.arange(16)*np.pi/8; r = np.where(np.arange(16) % 2, .22, .5); b.add_patch(Polygon(np.c_[2+r*np.cos(g), r*np.sin(g)], fc="#F2C14E", ec=DO, lw=.9, zorder=5)); b.text(2.75, .5, "E", ha="center", va="center", fontsize=9)
    luu(f, "ch1/figMZi.pdf")
def fig6Aspect():
    # Bảy điểm đo số hoá từ hình của Aspect, Grangier và Roger (1982). Cơ học lượng tử với thiết bị thật cho 0,955 cos 2 theta.
    T = np.array([0, 22.5, 30, 45, 60, 67.5, 90]); E = np.array([.949, .675, .467, -.010, -.481, -.683, -.952])
    f, a = plt.subplots(figsize=(.56*RONG, .4*RONG)); t = np.linspace(0, 90, 300)
    a.plot(t, np.cos(2*np.radians(t)), color=DO, label="cơ học lượng tử"); a.plot(t, 1-t/45, color=XANH, ls=(0, (5, 2)), label="mô hình biến số ẩn"); a.plot(T, E, "o", color="k", ms=4.2, zorder=5, label="thực nghiệm")
    a.set_xlim(-3, 93); a.set_ylim(-1.1, 1.1); a.set_xticks([0, 22.5, 45, 67.5, 90]); a.set_xticklabels(["0", "22,5", "45", "67,5", "90"]); a.set_yticks([-1, -.5, 0, .5, 1]); phay(a, "y"); a.set_xlabel(r"góc $\theta$ giữa hai kính phân cực (độ)"); a.set_ylabel("$E$", rotation=0, labelpad=5); a.legend(loc="upper right", borderaxespad=0, labelspacing=.3, bbox_to_anchor=(1.03, 1.04)); luu(f, "ch1/fig6Aspect.pdf")
def figTuongQuan():
    # Chỉ còn sơ đồ mô hình biến số ẩn. Đồ thị so sánh hai lí thuyết đã có ở fig6Aspect.
    f, b = plt.subplots(figsize=(.42*RONG, .4*RONG))
    b.set_aspect("equal"); b.axis("off"); b.set_xlim(-1.45, 1.55); b.set_ylim(-1.35, 1.35); al, be = 90, 35
    # hai nửa mặt phẳng cho A=+1 (quanh a), B=+1 (ngược b)
    b.add_patch(Wedge((0, 0), 1, al-90, be-90+180, fc="w", ec="none")); 
    b.add_patch(Wedge((0, 0), 1, be+90, al+90, fc=DON, ec=DO, hatch="////", lw=0)); b.add_patch(Wedge((0, 0), 1, be-90, al-90, fc=DON, ec=DO, hatch="////", lw=0)); b.add_patch(Circle((0, 0), 1, fc="none", ec="k", lw=.9))
    for g, c, n in ((al, XANH, "a"), (be, NAU, "b")):
        q = np.radians(g); p = q+np.pi/2; mt(b, (0, 0), (1.18*np.cos(q), 1.18*np.sin(q)), c, 1.3, 8); b.text(1.32*np.cos(q), 1.3*np.sin(q), rf"$\mathbf{{{n}}}$", color=c, ha="center", va="center"); b.plot([-np.cos(p), np.cos(p)], [-np.sin(p), np.sin(p)], color=c, lw=.9, ls=(0, (4, 2)))
    b.add_patch(Arc((0, 0), .6, .6, theta1=be, theta2=al, color="k", lw=.8)); b.text(.43*np.cos(np.radians(62)), .43*np.sin(np.radians(62)), r"$\theta$", ha="center", va="center", fontsize=8)
    luu(f, "ch1/figTuongQuan.pdf")
def figXoa():
    f, A = plt.subplots(1, 2, figsize=(.95*RONG, .375*RONG), sharey=True); d = np.linspace(0, 4*np.pi, 500)
    A[0].plot(d, 0*d+.5, color=XANH, lw=3.2, alpha=.35, label="photon 2 là H"); A[0].plot(d, 0*d+.5, color=DO, ls=(0, (4, 3)), label="photon 2 là V")
    A[1].plot(d, np.cos(d/2)**2, color=XANH, label=r"2 là $+$"); A[1].plot(d, np.sin(d/2)**2, color=DO, ls=(0, (5, 2)), label=r"2 là $-$"); A[1].plot(d, 0*d+.5, color="k", ls=(0, (1.2, 1.2)), lw=1.3, label="tất cả")
    for a, t in zip(A, ("(a)", "(b)")): a.set_xticks(np.pi*np.arange(5)); a.set_xticklabels(["0", "π", "2π", "3π", "4π"]); a.set_xlabel(r"độ lệch pha $\delta$"); a.set_ylim(0, 1.05); a.set_xlim(0, 4*np.pi); a.set_title(t, loc="left", pad=16 if 1 else 4); a.legend(loc="lower center", bbox_to_anchor=(.5, .99), ncol=3 if t == "(b)" else 2, columnspacing=.7, handletextpad=.35, handlelength=1.2, fontsize=7, borderaxespad=0)
    A[0].set_ylabel("xác suất photon 1 đến D1"); A[0].set_yticks([0, .5, 1]); phay(A[0], "y"); luu(f, "ch1/figXoa.pdf")
def figMatKetHop():
    f, A = plt.subplots(2, 3, figsize=(.95*RONG, .5*RONG), gridspec_kw=dict(height_ratios=[1, 1.15])); x = np.linspace(-6, 6, 500); E = np.exp(-x**2/14)
    for j, (g, t) in enumerate(((1, r"$t=0$"), (np.exp(-1), r"$t=\tau_\mathrm{D}$"), (0, r"$t\gg\tau_\mathrm{D}$"))):
        a = A[0, j]; a.fill_between(x, E*(1+g*np.cos(3.2*x))/2, color=XANHN, lw=0); a.plot(x, E*(1+g*np.cos(3.2*x))/2, color=XANH, lw=1.1); a.set_ylim(0, 1.05); a.set_xticks([]); a.set_yticks([]); a.set_title(t); a.set_xlabel("$x$", loc="right", labelpad=1)
        b = A[1, j]; b.set_aspect("equal"); b.axis("off"); b.set_xlim(-.3, 2.3); b.set_ylim(-.1, 2.1)
        for r in (0, 1):
            for c in (0, 1):
                v = .5 if r == c else .5*g; b.add_patch(Rectangle((c, 1-r), 1, 1, fc=MOTDAU(v*1.25), ec="k", lw=.8)); b.text(c+.5, 1.5-r, so(v, 2) if v else "0", ha="center", va="center", fontsize=8.5, color="w" if v > .4 else "k")
    A[0, 0].set_ylabel("$P(x)$"); A[1, 0].text(-.35, 1, r"$\rho_\mathrm{S}$", ha="right", va="center", fontsize=9); luu(f, "ch1/figMatKetHop.pdf")
H = [figTensor, figEPR, fig6Aspect, figBell, figMZi, figTuongQuan, figXoa, figMatKetHop]
if __name__ == "__main__":
    for h in H:
        if len(sys.argv) == 1 or h.__name__ in sys.argv[1:]: h()
