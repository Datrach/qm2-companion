"""Hình chương 7 (Moment động lượng). Chạy: python3 ch07_angular_momentum.py [tên hàm...]"""
import sys
from figure_style import *
from matplotlib.patches import Ellipse, Polygon, Rectangle, FancyArrowPatch, Circle, Arc
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def cat(fig, ten):
    """Lưu và cắt lề trắng, để cỡ in đúng bằng phần có nét vẽ."""
    luu(fig, ten, bbox_inches="tight", pad_inches=.02)
def trong(ax, x, y):
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")
def non(ax, L, m, c, nhan):
    h, r = m, np.sqrt(L*L-m*m); e = .16
    if m == 0:
        ax.add_patch(Ellipse((0, 0), 2*L, 2*L*e, fc=c, alpha=.12, lw=0)); ax.add_patch(Ellipse((0, 0), 2*L, 2*L*e, fill=False, ec=c, lw=.8))
    else:
        ax.add_patch(Polygon([(0, 0), (-r, h), (r, h)], fc=c, alpha=.12, lw=0)); ax.add_patch(Ellipse((0, h), 2*r, 2*r*e, fc=c, alpha=.22, lw=0))
        ax.add_patch(Ellipse((0, h), 2*r, 2*r*e, fill=False, ec=c, lw=.8)); ax.plot([-r, 0], [h, 0], c=c, lw=.8)
    mt(ax, (0, 0), (r, h), c, 1.4)
    ax.plot([r, L*1.12], [h, h], c=XAM, lw=.5, ls=(0, (3, 2))); ax.text(L*1.16, h, nhan, va="center", ha="left", fontsize=8)
def figLLz():
    fig, ax = plt.subplots(figsize=(2.5, 1.72)); L = np.sqrt(6); C = [XANH, LUC, XAM, "#B8860B", DO]
    t = np.linspace(0, 2*np.pi, 300); ax.plot(L*np.cos(t), L*np.sin(t), c="#999", lw=.6)
    for m, c in zip((2, 1, 0, -1, -2), C):
        n = "0" if m == 0 else ("−" if m < 0 else "")+("" if abs(m) == 1 else "2")+r"$\hbar$"
        non(ax, L, m, c, f"$m$ = {m}".replace("-", "−")+f",  $L_z$ = {n}")
    mt(ax, (0, -2.85), (0, 3.0), "k", .8); ax.text(.12, 2.95, "$z$", va="center")
    ax.text(-2.05, 2.05, r"$|L|=\sqrt{6}\,\hbar$", ha="right", va="bottom", fontsize=8); ax.plot([-2.1, -1.74], [2.08, 1.74], c=XAM, lw=.5)
    trong(ax, (-3.6, 5.5), (-2.95, 3.15)); cat(fig, "ch1/figLLz.pdf")
def figSSz():
    fig, ax = plt.subplots(figsize=(2.6, 1.5)); L = np.sqrt(3)/2
    t = np.linspace(0, 2*np.pi, 300); ax.plot(L*np.cos(t), L*np.sin(t), c="#999", lw=.6)
    non(ax, L, .5, XANH, r"$m_s=+\frac{1}{2}$,  $S_z=+\frac{1}{2}\hbar$"); non(ax, L, -.5, DO, r"$m_s=-\frac{1}{2}$,  $S_z=-\frac{1}{2}\hbar$")
    mt(ax, (0, -1.0), (0, 1.12), "k", .8); ax.text(.05, 1.1, "$z$", va="center")
    ax.text(-.72, .78, r"$|S|=\frac{\sqrt{3}}{2}\hbar$", ha="right", va="bottom", fontsize=8); ax.plot([-.74, -.62], [.76, .62], c=XAM, lw=.5)
    trong(ax, (-1.5, 2.35), (-1.05, 1.17)); cat(fig, "ch1/figSSz.pdf")
def _mui(ax, x, y, t, c, len_=.5, up=True):
    mt(ax, (x, y-(len_/2 if up else -len_/2)), (x, y+(len_/2 if up else -len_/2)), c, 1.2)
def figSternGerlach():
    # trục z hướng lên trong mọi ô, chùm bay theo x, khe dài theo y
    fig = plt.figure(figsize=(4.0, 1.86)); fig.set_layout_engine("none"); K = dict(ha="center", fontsize=8)
    a = fig.add_axes([0, .375, .70, .625]); b = fig.add_axes([.71, .375, .29, .625]); c = fig.add_axes([0, 0, 1, .38])
    a.add_patch(Rectangle((0, -.42), .95, .84, fc="#DDD", ec="k", lw=.8)); a.text(.47, 0, "lò\nbạc", va="center", **K)
    for x in (1.35, 1.85): a.plot([x, x], [.09, .62], c="k", lw=2); a.plot([x, x], [-.09, -.62], c="k", lw=2)
    a.text(1.6, -.74, "khe", va="top", **K)
    # nhìn ngang thì hai cực chỉ là hai hình chữ nhật, dạng nhọn và lõm nằm ở mặt cắt (b)
    a.add_patch(Rectangle((2.5, .50), 2.8, .72, fc=DON, ec=DO, lw=.8)); a.text(3.9, .86, "N", ha="center", va="center", fontweight="bold", color="#7A1F12")
    a.add_patch(Rectangle((2.5, -1.22), 2.8, .72, fc=XANHN, ec=XANH, lw=.8)); a.text(3.9, -.86, "S", ha="center", va="center", fontweight="bold", color=XANH)
    a.plot([.95, 2.6], [0, 0], c=XAM, lw=1.3); x = np.linspace(2.6, 5.2, 50); y = .042*(x-2.6)**2
    for s, m, l in ((1, XANH, "-"), (-1, DO, (0, (4, 1.6)))):
        a.plot(np.r_[x, 7.12], s*np.r_[y, y[-1]+.218*(7.12-5.2)], c=m, lw=1.3, ls=l)
        a.text(7.32, s*.71, rf"$S_z={'+' if s > 0 else '-'}\frac{{\hbar}}{{2}}$", va="center", fontsize=8)
    a.plot([7.17, 7.17], [-1.15, 1.15], c="k", lw=2.4, solid_capstyle="butt"); a.text(7.17, -1.24, "màn", va="top", **K)
    mt(a, (.1, .85), (.1, 1.42), "k", .8, 6); a.text(.2, 1.35, "$z$", va="center", fontsize=8); mt(a, (.1, .85), (.67, .85), "k", .8, 6); a.text(.76, .85, "$x$", va="center", fontsize=8)
    trong(a, (-.15, 8.75), (-1.62, 1.6)); a.text(-.62, 1.5, "(a)", va="center")
    # (b) mặt cắt vuông góc với chùm: cực N nhọn, cực S lõm; trường gần đúng là trường xuyên tâm quanh mũi nhọn
    T = np.array([0, .42]); R0 = 1.02; g = np.radians(np.linspace(-90-47, -90+47, 60)); vx, vy = T[0]+R0*np.cos(g), T[1]+R0*np.sin(g)
    b.add_patch(Polygon([(-1.15, 1.22), (1.15, 1.22), (1.15, .98), (0, .42), (-1.15, .98)], fc=DON, ec=DO, lw=.8)); b.text(0, .95, "N", ha="center", va="center", fontweight="bold", color="#7A1F12")
    b.add_patch(Polygon([*zip(vx, vy), (1.15, vy[-1]), (1.15, -1.22), (-1.15, -1.22), (-1.15, vy[0])], fc=XANHN, ec=XANH, lw=.8)); b.text(0, -.92, "S", ha="center", va="center", fontweight="bold", color=XANH)
    for q in (-42, -21, 0, 21, 42):
        u = np.array([np.sin(np.radians(q)), -np.cos(np.radians(q))]); mt(b, T+.06*u, T+(R0-.02)*u, XAM, .7, 5)
    b.plot([-.42, .42], [-.02, -.02], c="k", lw=2.2, solid_capstyle="butt", zorder=5); b.text(.60, -.02, "chùm", fontsize=8, ha="left", va="center")
    mt(b, (-1.3, -.1), (-1.3, .42), "k", .8, 6); b.text(-1.3, .56, "$z$", va="center", **K); mt(b, (-1.3, -.1), (-.82, -.1), "k", .8, 6); b.text(-.98, .08, "$y$", va="center", **K)
    trong(b, (-1.45, 1.3), (-1.62, 1.6)); b.text(-1.42, 1.5, "(b)", va="center")
    # (c) vết trên màn, gần đúng tỉ lệ: dài 0,8 mm theo y, tách khoảng 0,2 mm theo z
    w = 1.25; s = np.linspace(-1, 1, 200); h = .30*(1-s**2)
    for x0, k, ten in ((1.0, 0, "không có từ trường"), (4.35, 1, "cổ điển"), (7.7, 2, "quan sát")):
        c.add_patch(Rectangle((x0, -.55), 3.05, 1.1, fc="#F7F7F7", ec="k", lw=.6)); xc = x0+1.525; c.text(xc, -.66, ten, va="top", **K)
        if k == 0: c.plot([xc-w, xc+w], [0, 0], c="#444", lw=2, solid_capstyle="round")
        if k == 1: c.fill_between(xc+w*s, -h-.03, h+.03, color="#8A8A8A", lw=0)
        if k == 2:
            for q in (1, -1): c.plot(xc+w*s, q*h, c="#444", lw=2, solid_capstyle="round")
    mt(c, (.3, -.35), (.3, .32), "k", .8, 6); c.text(.13, .27, "$z$", va="center", **K); mt(c, (.3, -.35), (.85, -.35), "k", .8, 6); c.text(.72, -.16, "$y$", va="center", **K)
    trong(c, (-.2, 10.85), (-1.05, .72)); c.text(-.15, .62, "(c)", va="center"); cat(fig, "ch1/figSternGerlach.pdf")
def figSGnoitiep():
    fig, ax = plt.subplots(figsize=(3.45, 1.95)); fig.set_layout_engine("none"); ax.set_position([0, 0, 1, 1])
    H = [(0, "zz", (100, 0)), (-1.25, "zx", (50, 50)), (-2.5, "zxz", (50, 50))]
    TR = {"z": (r"$\alpha$", r"$\beta$"), "x": (r"$\alpha_x$", r"$\beta_x$")}
    for (y, ds, kq), chu_ in zip(H, "abc"):
        ax.text(-.62, y, f"({chu_})", va="center"); mt(ax, (-.25, y), (.2, y), "k", 1.1, 7); x = .2
        for i, t in enumerate(ds):
            c = XANH if t == "z" else DO; ax.add_patch(Rectangle((x, y-.44), .95, .88, fc=XANHN if t == "z" else DON, ec="k", lw=.8))
            ax.text(x+.40, y, f"SG${t}$", ha="center", va="center", fontsize=8.5); r = x+.95
            for d, dau in ((1, "+"), (-1, "−")): ax.text(r-.10, y+d*.24, dau, ha="center", va="center", fontsize=8)
            if i < len(ds)-1:
                mt(ax, (r, y+.24), (r+1.0, y+.24), c, 1.1, 7); ax.text(r+.5, y+.33, TR[t][0], ha="center", va="bottom", fontsize=8.5, color=c)
                mt(ax, (r, y-.24), (r+.5, y-.24), XAM, 1.1, 6); ax.plot([r+.54]*2, [y-.38, y-.10], c="k", lw=3, solid_capstyle="butt"); x = r+1.0
            else:
                for d, k, n in ((1, kq[0], 0), (-1, kq[1], 1)):
                    if k: mt(ax, (r, y+d*.24), (r+.5, y+d*.24), c, 1.1, 7)
                    ax.text(r+.58, y+d*.24, (TR[t][n]+", " if k else "")+f"{k} %", va="center", fontsize=8)
    trong(ax, (-.7, 6.5), (-3.0, .62)); cat(fig, "ch1/figSGnoitiep.pdf")
def figBloch():
    fig, (a, b) = plt.subplots(1, 2, figsize=(4.35, 1.8), width_ratios=[1, 1.35])
    # một phép chiếu trực giao chung cho mọi điểm: xoay 25 độ quanh z rồi nhìn từ trên xuống 17 độ
    de, ep = np.radians(25), np.radians(17)
    def P_(x, y, z): return np.array([y*np.cos(de)-x*np.sin(de), z*np.cos(ep)-(x*np.cos(de)+y*np.sin(de))*np.sin(ep)])
    t = np.linspace(0, 2*np.pi, 400); a.plot(np.cos(t), np.sin(t), c="k", lw=.8)
    X, Y = P_(np.cos(t), np.sin(t), 0*t); truoc = np.cos(t-de) > 0
    a.plot(np.where(truoc, X, np.nan), Y, c=XAM, lw=.7); a.plot(np.where(~truoc, X, np.nan), Y, c=XAM, lw=.6, ls=(0, (3, 2)))
    for v, n, d in (((2.35, 0, 0), "$x$", (-.08, -.12)), ((0, 1.45, 0), "$y$", (.12, 0)), ((0, 0, 1.45), "$z$", (.13, -.02))):
        q = P_(*v); mt(a, (0, 0), q, "k", .8, 7); a.text(*(q+d), n, ha="center", va="center")
    th, ph = np.radians(50), np.radians(68); st = np.sin(th); n = P_(st*np.cos(ph), st*np.sin(ph), np.cos(th)); q = P_(st*np.cos(ph), st*np.sin(ph), 0)
    mt(a, (0, 0), n, DO, 1.6, 9); a.plot([n[0], q[0]], [n[1], q[1]], c=DO, lw=.6, ls=(0, (2, 2))); a.plot([0, q[0]], [0, q[1]], c=DO, lw=.6, ls=(0, (2, 2)))
    a.text(n[0]+.09, n[1]+.02, r"$\mathbf{n}$", color=DO, va="center", fontsize=9)
    u = np.linspace(0, ph, 50); a.plot(*P_(.55*np.cos(u), .55*np.sin(u), 0*u), c="k", lw=.7); a.text(.11, -.42, r"$\varphi$", ha="center", va="center")
    u = np.linspace(0, th, 50); a.plot(*P_(.42*np.sin(u)*np.cos(ph), .42*np.sin(u)*np.sin(ph), .42*np.cos(u)), c="k", lw=.7); a.text(.17, .52, r"$\theta$", ha="center", va="center")
    for s, ten in ((1, r"$\alpha$"), (-1, r"$\beta$")): r = P_(0, 0, s); a.plot(*r, "o", c=XANH, ms=3.5); a.text(-.13 if s > 0 else 0, 1.14*s if s > 0 else -1.17, ten, ha="center", va="center", color=XANH, fontsize=9)
    trong(a, (-1.2, 1.5), (-1.3, 1.5)); a.text(-1.2, 1.45, "(a)", va="top")
    f = np.linspace(0, 720, 400); b.plot(f, (1+np.cos(np.radians(f)/2))/2, c=XANH); b.plot(f, (1+np.cos(np.radians(f)))/2, c=XAM, lw=.9, ls=(0, (4, 2.5)))
    b.set_xticks([0, 180, 360, 540, 720], ["0", "180°", "360°", "540°", "720°"]); b.set_ylim(-.04, 1.3); b.set_yticks([0, .5, 1]); phay(b, "y"); b.set_xlim(0, 725)
    b.set_xlabel(r"góc quay của spin $\vartheta$"); b.set_ylabel(r"cường độ $I$")
    b.text(360, .19, "spin 1/2", color=XANH, ha="center", fontsize=8); b.text(360, 1.05, "vector thông thường", color=XAM, ha="center", va="bottom", fontsize=8); b.text(-.24, 1.0, "(b)", transform=b.transAxes, va="top")
    cat(fig, "ch1/figBloch.pdf")
def figMagMoElec():
    fig, ax = plt.subplots(1, 2, figsize=(3.8, 1.42)); e = .3
    for a, dien, nhan in ((ax[0], True, "(a)"), (ax[1], False, "(b)")):
        c, c2 = (XANH, DO) if dien else (DO, XANH)
        a.add_patch(Ellipse((0, 0), 2.6, 2.6*e, fc="#F1F5F8" if dien else "#FBF1EF", ec=XAM, lw=.9))
        g = np.radians(-35 if dien else 145); P_ = np.array([1.3*np.cos(g), 1.3*e*np.sin(g)]); w = np.array([-np.sin(g), e*np.cos(g)])*1.05   # tiếp tuyến của quỹ đạo, ngược chiều kim đồng hồ
        mt(a, P_, P_+w, c, 1.3)
        a.add_patch(Circle((0, 0), .15, fc=c2, lw=0, zorder=4)); a.text(0, -.01, "+" if dien else "−", color="w", ha="center", va="center", fontsize=8, zorder=5)
        a.add_patch(Circle(P_, .13, fc=c, lw=0, zorder=4)); a.text(P_[0], P_[1]-.01, "−" if dien else "+", color="w", ha="center", va="center", fontsize=8, zorder=5)
        if dien:
            a.text(*(P_+w+[.05, .03]), r"$\mathbf{v}$", va="bottom", ha="center"); mt(a, (0, .17), (0, 1.3), "k", 1.3); a.text(.1, 1.2, r"$\mathbf{L}$", va="center")
            mt(a, (0, -.17), (0, -1.2), LUC, 1.3); a.text(.1, -1.1, r"$\boldsymbol{\mu}_l$", va="center", color=LUC)
            u = P_/np.hypot(*P_); mt(a, .16*u, P_-.14*u, "k", .8, 6); a.text(.62, .0, r"$\mathbf{r}$", va="center", ha="center")
            v = np.radians(np.linspace(215, 165, 30)); a.plot(1.5*np.cos(v), 1.5*e*np.sin(v), c=LUC, lw=1); mt(a, (1.5*np.cos(v[-4]), 1.5*e*np.sin(v[-4])), (1.5*np.cos(v[-1]), 1.5*e*np.sin(v[-1])+.02), LUC, 1, 7); a.text(-1.62, -.02, "$I$", color=LUC, ha="right", va="center")
            a.text(P_[0]+.05, P_[1]-.2, "điện tử", ha="center", va="top", fontsize=8); a.text(-.22, .0, "hạt nhân", ha="right", va="center", fontsize=8)
        else:
            a.text(*(P_+w+[-.05, -.06]), r"$-\mathbf{v}$", va="top", ha="center"); mt(a, (0, .17), (0, 1.3), LUC, 1.3); a.text(.1, 1.2, r"$\mathbf{B}_\mathrm{so}$", va="center", color=LUC)
            a.text(P_[0], P_[1]+.2, "hạt nhân", ha="center", va="bottom", fontsize=8); a.text(.22, 0, "điện tử", ha="left", va="center", fontsize=8)
        a.text(-1.95, 1.42, nhan, va="top"); trong(a, (-2.0, 1.75), (-1.25, 1.45))
    cat(fig, "ch1/figMagMoElec.pdf")
def figHTermSymbol():
    fig, ax = plt.subplots(figsize=(3.5, 2.3)); X0, X1 = 0, 1.2
    def muc(y, ten, con):
        ax.plot([X0, X1], [y, y], c="k", lw=1.2); ax.text(X0-.12, y, ten, ha="right", va="center")
        for yy, x, t, c, tren in con:
            ax.plot([X1, x], [y, yy], c=XAM, lw=.5, ls=(0, (3, 2)), zorder=1); ax.plot([x, x+1.35], [yy, yy], c=c, lw=1.3, zorder=3)
            ax.text(x+(1.48 if tren < 9 else .95), yy+(tren if tren < 9 else -.06), t, va="center" if tren < 9 else "top", ha="left" if tren < 9 else "center", fontsize=8, zorder=4)
    S = lambda L, J: rf"$^2\mathrm{{{L}}}_{{{J}}}$"
    # độ dịch trong mỗi n tỉ lệ với n/(J+1/2) - 3/4, tức 9:3:1 với n = 3 và 5:1 với n = 2; mỗi n có hệ số phóng to riêng
    d = lambda n, J: n/(J+.5)-.75
    y1, y2, y3 = 0, 1.62, 3.55; k2, k3 = .62, .45
    muc(y1, "$n=1$", [(y1-.5*d(1, .5), 2.1, S("S", "1/2"), XANH, 0)])
    a1, a2 = y2-k2*d(2, .5), y2-k2*d(2, 1.5); muc(y2, "$n=2$", [(a1, 2.1, S("S", "1/2"), XANH, 0), (a1, 4.6, S("P", "1/2"), LUC, 0), (a2, 4.6, S("P", "3/2"), LUC, -.05)])
    b1, b2, b3 = (y3-k3*d(3, J) for J in (.5, 1.5, 2.5))
    muc(y3, "$n=3$", [(b1, 2.1, S("S", "1/2"), XANH, 0), (b1, 4.6, S("P", "1/2"), LUC, 9), (b2, 4.6, S("P", "3/2"), LUC, 9), (b2, 7.1, S("D", "3/2"), DO, -.05), (b3, 7.1, S("D", "5/2"), DO, .07)])
    for x, d, c in ((5.92, b3, a2), (5.63, b2, a2), (4.68, b2, a1)): mt(ax, (x+1.05*(d-c), d), (x, c), DO, 1.0, 7)      # ba mũi tên cùng độ dốc nên song song
    ax.text(7.35, 2.25, r"H$_\alpha$", color=DO, fontsize=8.5)
    ax.annotate("", (7.0, a2), (7.0, a1), arrowprops=dict(arrowstyle="<->", lw=.7, shrinkA=0, shrinkB=0)); ax.text(7.12, (a1+a2)/2, r"$4{,}5\cdot10^{-5}$ eV", va="center", fontsize=8)
    for x, t in ((X0+.6, "Bohr"), (2.78, "$l=0$"), (5.28, "$l=1$"), (7.78, "$l=2$")): ax.text(x, 3.92, t, ha="center", fontsize=8.5)
    mt(ax, (-1.45, -.3), (-1.45, 4.0), "k", .8, 7); ax.text(-1.45, 4.08, "$E$", ha="center", va="bottom")
    ax.set_xlim(-1.6, 9.35); ax.set_ylim(-.35, 4.35); ax.axis("off"); cat(fig, "ch1/figHTermSymbol.pdf")
def figLrl():
    fig, (a, b) = plt.subplots(1, 2, figsize=(3.6, 1.55)); ec = .6; t = np.linspace(0, 2*np.pi, 400); r = (1-ec**2)/(1+ec*np.cos(t))
    a.plot(r*np.cos(t), r*np.sin(t), c=XANH); a.add_patch(Circle((0, 0), .06, fc="#B8860B", lw=0, zorder=5)); D = .33
    for g in (0, 105, 180):
        g = np.radians(g); R = (1-ec**2)/(1+ec*np.cos(g)); q = np.array([R*np.cos(g), R*np.sin(g)]); a.add_patch(Circle(q, .045, fc=DO, lw=0, zorder=5)); mt(a, q, q+[D, 0], DO, 1.2, 7)
    mt(a, (0, 0), (D, 0), DO, 1.2, 7); a.text(.80, .06, r"$\mathbf{A}$", color=DO, va="bottom", ha="center"); a.text(-.55, 0, "$V=-k/r$", ha="center", va="center", fontsize=8.5)
    trong(a, (-1.8, 1.0), (-1.1, 1.1)); a.text(-1.78, 1.08, "(a)", va="top")
    gm = .93; t = np.linspace(0, 3*2*np.pi/gm, 1500); r = (1-ec**2)/(1+ec*np.cos(gm*t)); b.plot(r*np.cos(t), r*np.sin(t), c=XANH, lw=.9)
    b.add_patch(Circle((0, 0), .06, fc="#B8860B", lw=0, zorder=5))
    for k in range(4): g = 2*np.pi*k/gm; mt(b, (0, 0), (.95*np.cos(g), .95*np.sin(g)), DO, 1.1, 7); b.text(1.1*np.cos(g), 1.1*np.sin(g), str(k+1), color=DO, fontsize=8, ha="center", va="center")
    trong(b, (-1.75, 1.3), (-1.62, 1.22)); b.text(-1.72, 1.2, "(b)", va="top"); cat(fig, "ch1/figLrl.pdf")
if __name__ == "__main__":
    F = {k: v for k, v in globals().items() if k.startswith("fig") and callable(v)}
    for k in sys.argv[1:] or F: F[k]()
