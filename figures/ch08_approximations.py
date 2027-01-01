"""Hình chương 8 (Các phương pháp gần đúng). Chạy: python3 ch08_approximations.py [tên hàm...]"""
import sys
from figure_style import *
from ch07_angular_momentum import mt, trong
from matplotlib.patches import Ellipse, Polygon, Rectangle, Circle
from scipy.special import airy
MUB = 5.7883818e-5; AL2 = 1/137.036**2; VANG = "#B8860B"
def song(ax, p, q, c=DO, n=5, a=.09, lw=1.0, dau=True):
    p, q = np.array(p, float), np.array(q, float); d = q-p; L = np.hypot(*d); u = d/L; v = np.array([-u[1], u[0]])
    t = np.linspace(0, L-.16*(1 if dau else 0), 200); w = a*np.sin(2*np.pi*n*t/t[-1]); x = p+t[:, None]*u+w[:, None]*v; ax.plot(x[:, 0], x[:, 1], c=c, lw=lw)
    if dau: mt(ax, q-.2*u, q, c, lw, 7)
def vach(ax, x, y, w, c="k", lw=1.3): ax.plot([x, x+w], [y, y], c=c, lw=lw, solid_capstyle="butt")
def noi(ax, p, q): ax.plot([p[0], q[0]], [p[1], q[1]], c=XAM, lw=.5, ls=(0, (3, 2)))
def figHeCoordinates():
    fig, ax = plt.subplots(figsize=(.62*RONG, .4*RONG)); O, A, B = np.array([0, 0]), np.array([-.75, 1.2]), np.array([1.7, .75])
    mt(ax, O, A*.915, XANH); mt(ax, O, B*.935, XANH); mt(ax, A, A+(B-A)*.953, DO)
    ax.add_patch(Circle(O, .15, fc=DO, lw=0, zorder=5)); ax.text(0, -.012, "+2", color="w", ha="center", va="center", fontsize=5.5, zorder=6); ax.text(.0, -.24, "hạt nhân", ha="center", va="top")
    for P_, t, ha, dx in ((A, "điện tử 1", "right", -.25), (B, "điện tử 2", "left", .25)):
        ax.add_patch(Circle(P_, .115, fc=XANH, lw=0, zorder=5)); ax.text(*P_, "−", color="w", ha="center", va="center", fontsize=6.5, zorder=6); ax.text(P_[0]+dx, P_[1], t, ha=ha, va="center")
    ax.text(-.52, .5, r"$\mathbf{r}_1$", ha="right", color=XANH); ax.text(1.0, .14, r"$\mathbf{r}_2$", color=XANH); ax.text(.52, 1.1, r"$\mathbf{r}_{12}$", color=DO)
    trong(ax, (-2.4, 3.35), (-.78, 1.5)); luu(fig, "ch1/figHeCoordinates.pdf")
def figPioneer():
    """Tấm khắc trên tàu Pioneer 10 và 11, vẽ lại đúng toạ độ và tỉ lệ của bản khắc (1280 x 1014), tên và số thập phân ghi thêm ở dưới. Vạch dọc là số 1, vạch ngang là số 0."""
    import json; D = json.load(open(Path(__file__).with_name("pioneer.json")))
    from matplotlib.collections import LineCollection
    from matplotlib.path import Path as Duong; from matplotlib.patches import PathPatch
    khoi = lambda Q: Duong.make_compound_path(*[Duong(np.array(q), closed=True) for q in Q])
    fig, ax = plt.subplots(figsize=(RONG, RONG*1080/1292)); ax.set_xlim(-6, 1286); ax.set_ylim(1080, 0); ax.axis("off"); ax.set_aspect("equal")
    n = lambda P, m=XAM, l=.7, z=2: ax.plot(*np.array(P, float).T, c=m, lw=l, solid_capstyle="round", zorder=z)
    c = lambda x, y, s, **k: ax.text(x, y, s, **{"fontsize": 7, "ha": "center", "va": "center", "linespacing": .95, **k})
    # (d) tàu vũ trụ
    y = np.linspace(18, 781, 80); an = np.c_[737+136*((y-399.5)/381.5)**2, y]; NEN = "#E4EAEE"
    ax.fill([635, 726, 726, 635], [245, 245, 557, 557], fc=NEN, ec=XAM, lw=.7, zorder=1); ax.fill(*an.T, fc=NEN, ec=XAM, lw=.7, zorder=1)
    for a in ((873, 267), (873, 398), (873, 531)): n([a, (1207, 398)])
    # (b) bản đồ sao xung
    O = (363, 506); dau = [(670, 101), (322, 223), (437, 314), (496, 357), (612, 443), (777, 634), (482, 641), (613, 912), (336, 799), (249, 645), (175, 569), (38, 538), (66, 521), (183, 379)]
    het = [346/508, 94/286, 24/206, 33/200, 67/257, 256/433, 20/180, 1, 139/294, 9/180, 26/198, 167/327, 106/297, 60/220]
    for (a, b), t in zip(dau, het): n([O, (O[0]+(a-O[0])*t, O[1]+(b-O[1])*t)], XANH, .8, 3)
    ax.add_collection(LineCollection([[(a, b), (e, f)] for a, b, e, f in D["vach"]], colors=XANH, lw=.75, capstyle="butt", zorder=3))
    for a, b, g in ((351, 424, 82), (317, 474, 35), (563, 240, -52), (579, 573, 17), (397, 498, -14), (270, 511, -3), (215, 520, -6), (352, 635, 93), (609, 907, 58)):
        q = np.radians(g+90); n([(a-5*np.cos(q), b-5*np.sin(q)), (a+5*np.cos(q), b+5*np.sin(q))], XANH, .8, 3)
    n([O, (1212, 505)], XANH, .8, 2); n([(1212, 497), (1212, 513)], XANH, .8, 3); ax.add_patch(Circle(O, 6, fc=XANH, lw=0, zorder=4))
    c(1216, 592, "tâm\nNgân hà", color=XANH)
    # (a) hai trạng thái của hydrogen
    for x, e0, s0 in ((266, 74, -1), (428, 51, 1)):      # điện tử ở trên, hạt nhân ở dưới, vạch là hướng của spin
        ax.add_patch(Circle((x, 108), 43, fc="none", ec=DO, lw=1.1, zorder=3))
        for e, h in ((96, 1), (e0, s0)): ax.add_patch(Circle((x, e), 4.2, fc=DO, lw=0, zorder=4)); n([(x, e), (x, e+22*h)], DO, 1, 4)
    n([(314, 108), (380, 108)], DO, 1); n([(347, 113), (347, 121)], DO, 1); c(347, 176, "1 đơn vị = 21,1 cm", color=DO)
    # (c) con người
    for t in ("nam", "nu"): ax.add_patch(PathPatch(khoi(D[t]), fc="#F9E8E4", lw=0, zorder=5)); ax.add_patch(PathPatch(khoi(D[t+"_net"]), fc=DO, lw=0, zorder=6))
    for b in (267, 765): n([(1228, b), (1262, b)], "k", .9)
    K = 538
    for i in range(3): n([(1245, K-44+i*13), (1245, K-36+i*13)], "k", .9)
    n([(1239, K), (1251, K)], "k", .9); c(1272, K-22, "8")
    # (e) hệ Mặt Trời
    H = ((93, 924, 45, "Mặt\nTrời", "", 0, 0, 0, 0), (227, 940, 4.5, "Thuỷ", "1010", 10, 217, 238, 920), (320, 941, 4.5, "Kim", "10011", 19, 307, 334, 962.5), (413, 941, 4.5, "Trái\nĐất", "11010", 26, 400, 425, 920), (505, 942, 4.5, "Hoả", "100111", 39, 490, 522, 962.5), (591, 943, 15, "Mộc", "10000110", 134, 566, 614, 921), (685, 943, 15, "Thổ", "11110111", 247, 667, 704, 965), (779, 943, 8.5, "Thiên\nVương", "111101111", 495, 759, 799, 921), (873, 943, 8.5, "Hải\nVương", "1100001100", 780, 841, 905, 965), (966, 944, 4, "Diêm\nVương", "1111111100", 1020, 943, 990, 922))
    for x, Y, r, t, m, so_, x0, x1, ym in H:
        ax.add_patch(Circle((x, Y), r, fc="#F9E8E4" if r == 45 else "#FFFFFF" if so_ != 26 else XANH, ec=DO if r == 45 else XANH, lw=1 if r > 5 else .8, zorder=4)); c(x, 1012, t)
        if not m: continue
        L = [7 if q == "0" else 2.4 for q in m]; g = ((x1-x0)-sum(L))/(len(L)-1)
        if g < 1.9: L = [5.2 if q == "0" else 2 for q in m]; g = ((x1-x0)-sum(L))/(len(L)-1)
        p = x0
        for q, l in zip(m, L): n([(p, ym), (p+l, ym)] if q == "0" else [(p+l/2, ym-4), (p+l/2, ym+4)], "k", .6, 4); p += l+g
        c(x, 1060, str(so_), color=XAM)
    n([(659, 943), (711, 943)], XANH, 1.1, 5)
    t = np.linspace(0, 1, 60)[:, None]; B = lambda *p: (1-t)**3*np.array(p[0])+3*t*(1-t)**2*np.array(p[1])+3*t*t*(1-t)*np.array(p[2])+t**3*np.array(p[3])
    d = np.r_[B((419, 948), (440, 962), (452, 970.5), (490, 970.5)), B((580, 970.5), (645, 970.5), (671, 920), (681, 863))]
    n(d, DO, 1, 3); n([(669, 871), (682, 861), (686, 877)], DO, 1, 4)
    W = lambda P: np.array(P, float)@np.array([[.88, -.47], [.47, .88]])+(686, 825)
    yy = np.linspace(-16, 16, 20); ax.fill(*W(np.c_[9-9*(yy/16)**2, yy]).T, fc=DON, ec=DO, lw=.8, zorder=5); n(W([(0, -16), (-24, 0), (0, 16)]), DO, .8, 5); ax.fill(*W([(13, -9), (22, -9), (22, 9), (13, 9)]).T, fc=DON, ec=DO, lw=.8, zorder=5)
    for x, b, s in ((196, 60, "(a)"), (110, 330, "(b)"), (1000, 232, "(c)"), (680, 218, "(d)"), (12, 880, "(e)")): c(x, b, s, fontsize=9)
    luu(fig, "ch1/figPioneer.pdf")

def figFineStructure():
    fig, ax = plt.subplots(figsize=(.693*RONG, .45*RONG)); s = 1/42
    y3, y2 = 3.0, 0.0; vach(ax, 0, y3, 1.3); vach(ax, 0, y2, 1.3); ax.text(-.1, y3, "$n=3$", ha="right", va="center"); ax.text(-.1, y2, "$n=2$", ha="right", va="center")
    mt(ax, (.65, y3), (.65, y2+.02), DO, 1.1); ax.text(.75, 1.5, r"H$\alpha$", color=DO)
    E3 = [(-20.13, "1/2", 3.0-.905, r"3s$_{1/2}$, 3p$_{1/2}$"), (-6.71, "3/2", 3.0-.32, r"3p$_{3/2}$, 3d$_{3/2}$"), (-2.24, "5/2", 3.0-.10, r"3d$_{5/2}$")]; E2 = [(-56.60, "1/2", -1.13, r"2s$_{1/2}$, 2p$_{1/2}$"), (-11.32, "3/2", -.23, r"2p$_{3/2}$")]
    for e, j, y, t in E3+E2:
        Y0 = y3 if y > 1.5 else y2; ax.plot([1.3, 2.2, 7.3], [Y0, Y0, Y0], c=XAM, lw=.5, ls=(0, (3, 2))) if e in (-2.24, -11.32) else None
        noi(ax, (1.3, Y0), (2.2, y)); vach(ax, 2.2, y, 5.1, XANH); ax.text(7.4, y+{"5/2": .05, "3/2": -.05 if y > 1 else 0}.get(j, 0), t, va="center", fontsize=7.5); ax.text(11.3, y+{"5/2": .05, "3/2": -.05 if y > 1 else 0}.get(j, 0), so(e, 2), va="center", ha="right", fontsize=7.5)
    ax.text(11.3, 3.42, r"$E_\mathrm{fs}^1$ ($\mu$eV)", ha="right", fontsize=8); ax.text(.65, 3.42, "Bohr", ha="center"); ax.text(4.7, 3.42, "Cấu trúc tinh tế", ha="center")
    y = {"1/2": 2.095, "3/2": 2.68, "5/2": 2.90}; z = {"1/2": -1.13, "3/2": -.23}
    for i, (a, b, x) in enumerate((("1/2", "1/2", 2.7), ("3/2", "1/2", 3.5), ("5/2", "1/2", 4.3), ("1/2", "3/2", 5.1), ("3/2", "3/2", 5.9), ("5/2", "3/2", 6.7)), 1):
        cam = i == 3; mt(ax, (x, y[a]), (x, z[b]+.02), XAM if cam else DO, .9 if cam else 1.1, 7, ls=(0, (3, 2)) if cam else "-")
        ax.text(x, 1.1, str(i), ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="none", pad=1.2))
    ax.text(4.3, .72, "cấm", ha="center", va="center", fontsize=7.5, color=XAM, bbox=dict(fc="w", ec="none", pad=.8))
    ax.set_xlim(-1.1, 11.4); ax.set_ylim(-1.25, 3.65); ax.axis("off"); luu(fig, "ch1/figFineStructure.pdf")
def figLamb():
    fig, ax = plt.subplots(figsize=(.70*RONG, .385*RONG))
    ax.text(.55, 2.55, "Bohr", ha="center"); ax.text(3.0, 2.55, "Dirac", ha="center"); ax.text(6.2, 2.55, "QED", ha="center")
    vach(ax, 0, 2.1, 1.1); ax.text(-.1, 2.1, "$n=2$", ha="right", va="center")
    noi(ax, (1.1, 2.1), (2.3, 1.65)); noi(ax, (1.1, 2.1), (2.3, 0)); vach(ax, 2.3, 1.65, 1.4, LUC); vach(ax, 2.3, 0, 1.4, XANH)
    ax.text(3.0, 1.73, "$j=3/2$", ha="center", va="bottom", fontsize=8); ax.text(3.0, -.09, "$j=1/2$", ha="center", va="top", fontsize=8)
    noi(ax, (3.7, 1.65), (4.9, 1.65)); noi(ax, (3.7, 0), (4.9, .42)); noi(ax, (3.7, 0), (4.9, 0)); vach(ax, 4.9, 1.65, 2.4, LUC); vach(ax, 4.9, .42, 2.4, DO); vach(ax, 4.9, 0, 2.4, XANH)
    for y, t in ((1.65, r"2p$_{3/2}$"), (.42, r"2s$_{1/2}$"), (0, r"2p$_{1/2}$")): ax.text(7.4, y, t, va="center", fontsize=8.5)
    f = dict(arrowstyle="<->", lw=.7, shrinkA=0, shrinkB=0); ax.annotate("", (5.08, 0), (5.08, .42), arrowprops=f); ax.text(5.18, .20, "1057,8 MHz", va="center", fontsize=7)
    ax.annotate("", (6.95, 0), (6.95, 1.65), arrowprops=f); ax.text(6.85, 1.02, "10,97 GHz", va="center", ha="right", fontsize=8)
    ax.set_xlim(-.95, 8.3); ax.set_ylim(-.45, 2.85); ax.axis("off"); luu(fig, "ch1/figLamb.pdf")
def figJLS():
    fig, (a, b) = plt.subplots(1, 2, figsize=(.70*RONG, .40*RONG))
    for ax, t, s in ((a, "(a)", r"$B\ll B_\mathrm{so}$"), (b, "(b)", r"$B\gg B_\mathrm{so}$")):
        mt(ax, (0, -.6), (0, 3.1), "k", .8, 7); ax.text(.09, 3.02, r"$\mathbf{B}$", va="center"); ax.text(-1.95, 3.5, t+"  "+s, va="top")
    g = np.radians(62); u = np.array([np.cos(g), np.sin(g)]); n = np.array([-u[1], u[0]]); J = 2.55*u; Lv = 1.75*u+.62*n; 
    e_ = np.linspace(0, 2*np.pi, 200); c0 = np.array([0, J[1]]); a.plot(c0[0]+J[0]*np.cos(e_), c0[1]+.2*J[0]*np.sin(e_), c=XAM, lw=.7, ls=(0, (4, 2)))
    a.add_patch(Ellipse(1.75*u, 2*.62, .30, angle=np.degrees(g)-90, fill=False, ec=XAM, lw=.7, ls=(0, (4, 2))))
    mt(a, (0, 0), J, XANH, 1.7, 10); mt(a, (0, 0), Lv, LUC, 1.4); mt(a, Lv, J, DO, 1.4)
    a.text(J[0]+.08, J[1]+.02, r"$\mathbf{J}$", color=XANH, va="bottom"); a.text(.55*Lv[0]-.42, .62*Lv[1], r"$\mathbf{L}$", color=LUC, ha="center"); a.text(*(Lv+J)/2+[-.02, .10], r"$\mathbf{S}$", color=DO, ha="right", va="bottom")
    for v, c, t, dx in (((1.35, 1.75), LUC, r"$\mathbf{L}$", .1), ((-.72, .95), DO, r"$\mathbf{S}$", -.1)):
        r = abs(v[0]); b.add_patch(Ellipse((0, v[1]), 2*r, .4*r, fill=False, ec=XAM, lw=.7, ls=(0, (4, 2)))); mt(b, (0, 0), v, c, 1.5); b.text(v[0]+dx, v[1]+.05, t, color=c, ha="left" if dx > 0 else "right", va="bottom")
    for ax in (a, b): trong(ax, (-2.0, 2.0), (-.65, 3.55))
    luu(fig, "ch1/figJLS.pdf")
def figZeeman():
    fig, ax = plt.subplots(figsize=(.70*RONG, .47*RONG)); d = .36
    ax.text(.7, 4.55, "$B=0$", ha="center"); ax.text(5.0, 4.55, r"$B\neq0$", ha="center")
    C = {1: DO, 0: XANH, -1: LUC}
    for y0, l in ((3.4, 2), (.5, 1)):
        vach(ax, 0, y0, 1.4); ax.text(-.1, y0, f"$l={l}$", ha="right", va="center")
        for m in range(-l, l+1): noi(ax, (1.4, y0), (2.4, y0+m*d)); vach(ax, 2.4, y0+m*d, 5.3); ax.text(7.8, y0+m*d, f"$m_l={m}$".replace("-", "−") if m >= 0 else f"$m_l=-{-m}$", va="center", fontsize=7)
    mt(ax, (.7, 3.4), (.7, .5), "k", 1.1); ax.text(.82, 1.95, r"$\nu_0$")
    for k, (q, xs) in enumerate(((1, (2.8, 3.25, 3.7)), (0, (4.6, 5.05, 5.5)), (-1, (6.4, 6.85, 7.3)))):
        for x, mf in zip(xs, (-1, 0, 1)): mt(ax, (x, 3.4+(mf+q)*d), (x, .5+mf*d), C[q], .9, 6)
        t = {1: r"$\nu_0+\Delta\nu$", 0: r"$\nu_0$", -1: r"$\nu_0-\Delta\nu$"}[q]; ax.text(xs[1], -.33, t, ha="center", color=C[q], fontsize=7.5)
        ax.text(xs[1], -.80, r"$\Delta m_l=%s$" % {1: "-1", 0: "0", -1: "+1"}[q], ha="center", fontsize=7)
    ax.set_xlim(-1.0, 9.4); ax.set_ylim(-.95, 4.9); ax.axis("off"); luu(fig, "ch1/figZeeman.pdf")
E2 = -3.4014*AL2*1e6
def figFsZeeman():
    fig, (a, b) = plt.subplots(1, 2, figsize=(.84*RONG, .52*RONG)); 
    def rai(y, dmin):
        o = np.argsort(y); z = np.array(y, float)[o]
        for _ in range(500):
            for i in range(len(z)-1):
                if z[i+1]-z[i] < dmin: m = (z[i+1]+z[i])/2; z[i], z[i+1] = m-dmin/2, m+dmin/2
        r = np.empty(len(z)); r[o] = z; return r
    B = MUB*.1*1e6; W = [(1, 5/16, 1), (2, 5/16, -1), (3, 5/16, 1/3), (4, 5/16, -1/3), (5, 1/16, 2/3), (6, 1/16, -2/3), (7, 1/16, 2), (8, 1/16, -2)]
    S = [(1, 5/16, 1), (2, 5/16, -1), (3, 7/48, 1), (4, 7/48, -1), (5, 1/16, 2), (6, 11/48, 0), (7, 11/48, 0), (8, 1/16, -2)]
    for ax, D, b0, t in ((a, W, B, r"(a) $B=0{,}1$ T"), (b, S, MUB*2*1e6, "(b) $B=2$ T")):
        ax.set_title(t, loc="left"); f = [E2*x[1] for x in D]; y = [E2*x[1]+x[2]*b0 for x in D]; H = max(y+[0])-min(y+[0]); lab = rai(y, H*.072)
        ax.plot([0, .9], [0, 0], c="k", lw=1.2)
        for (n, _, g), u, v, w in zip(D, f, y, lab):
            c = XANH if g > 0 else (DO if g < 0 else XAM); noi(ax, (.9, 0), (1.4, u)); vach(ax, 1.4, u, .9); noi(ax, (2.3, u), (2.9, v)); vach(ax, 2.9, v, .9, c); ax.plot([3.8, 4.05], [v, w], c=XAM, lw=.4); ax.text(4.1, w, rf"$|{n}\rangle$", va="center", fontsize=7)
        ax.set_xlim(-.1, 5.0); ax.set_xticks([.45, 1.85, 3.35], [r"$E_2^0$", "tinh tế", "Zeeman"]); ax.tick_params(axis="x", length=0); ax.spines["bottom"].set_visible(False); ax.set_ylim(min(y+[0])-.06*H, max(y+[0])+.06*H)
    a.set_ylabel(r"$E-E_2^0$ ($\mu$eV)"); luu(fig, "ch1/figFsZeeman.pdf")
def figFsZeeInter():
    fig, ax = plt.subplots(figsize=(.66*RONG, .47*RONG)); B = np.linspace(0, 2, 300); b = MUB*B*1e6; g = -E2/16
    P_, M = np.sqrt(4*g*g+2/3*g*b+b*b/4), np.sqrt(4*g*g-2/3*g*b+b*b/4)
    D = [(7, -g+2*b, XANH, "-", 0), (5, -3*g+b/2+P_, LUC, "-", 8), (1, -5*g+b, DO, "-", -10), (6, -3*g-b/2+M, VANG, "-", 14), (3, -3*g+b/2-P_, LUC, "--", -12), (4, -3*g-b/2-M, VANG, "--", 8), (2, -5*g-b, DO, "--", -9), (8, -g-2*b, XANH, "--", 0)]
    for n, y, c, k, d in D: ax.plot(B, y, c=c, ls=k, lw=1.2); ax.text(2.04, y[-1]+d, f"$E_{n}$", va="center", color=c, fontsize=7.5)
    ax.text(2.33, 262, r"$m_l+2m_s$", ha="center", va="bottom", fontsize=7)
    for y, s_ in ((2*b[-1]-g, "2"), (b[-1]-3.6*g, "1"), (-3.6*g, "0"), (-b[-1]-3.6*g, "−1"), (-2*b[-1]-g, "−2")): ax.text(2.33, y, s_, ha="center", va="center", fontsize=7)
    ax.annotate("$j=3/2$", (0, -g), (.06, 105), fontsize=7, arrowprops=dict(arrowstyle="-", lw=.5, color=XAM, shrinkA=0, shrinkB=1)); ax.annotate("$j=1/2$", (0, -5*g), (.06, -190), fontsize=7, arrowprops=dict(arrowstyle="-", lw=.5, color=XAM, shrinkA=0, shrinkB=1))
    ax.set_xlim(0, 2); ax.set_xlabel("$B$ (T)"); ax.set_ylabel(r"$E-E_2^0$ ($\mu$eV)"); ax.set_xticks([0, .5, 1, 1.5, 2]); ax.set_yticks([-200, -100, 0, 100, 200]); phay(ax, "x"); luu(fig, "ch1/figFsZeeInter.pdf")
def figPTtime():
    fig, ax = plt.subplots(figsize=(.45*RONG, .33*RONG)); t = np.linspace(0, 5.4, 400); ax.plot(t, np.sin(np.pi*t/2)**2, c=XANH)
    ax.set_xticks([0, 1, 2, 3, 4, 5], ["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$", r"$5\pi$"]); ax.set_yticks([0, .5, 1]); phay(ax, "y"); ax.set_xlabel(r"$|\omega_{21}-\omega|\,t$"); ax.set_ylabel(r"$P_2\,/\,P_\mathrm{max}$"); ax.set_ylim(0, 1.08); ax.set_xlim(0, 5.4); ax.set_title("(a)", loc="left"); luu(fig, "ch1/figPTtime.pdf")
def figPTtime2():
    fig, ax = plt.subplots(figsize=(.45*RONG, .33*RONG)); x = np.linspace(-5, 5, 800)
    ax.plot(x, np.sinc(x)**2, c=XANH); ax.plot(x, .25*np.sinc(x/2)**2, c=DO, ls="--", lw=1.1)
    ax.text(.65, .82, "lúc $2t$", color=XANH, fontsize=7.5); ax.text(1.45, .22, "lúc $t$", color=DO, fontsize=7.5)
    ax.set_xticks([-4, -2, 0, 2, 4]); ax.set_xticklabels([r"$-4\pi$", r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$"]); ax.set_yticks([0, .25, .5, .75, 1], ["0", "1", "2", "3", "4"]); ax.set_xlabel(r"$(\omega-\omega_{21})\,t$"); ax.set_ylabel(r"$P_2\,/\,P_0(t)$"); ax.set_ylim(0, 1.08); ax.set_title("(b)", loc="left"); luu(fig, "ch1/figPTtime2.pdf")
def figEM():
    fig, ax = plt.subplots(figsize=(.55*RONG, .30*RONG)); y = np.linspace(0, 4*np.pi, 400); ex = np.array([-.55, -.42]); s = .62
    mt(ax, (-.4, 0), (4*np.pi*s+.7, 0), "k", .8, 7); mt(ax, (0, -1.3), (0, 1.75), "k", .8, 7); mt(ax, -1.6*ex, 2.4*ex, "k", .8, 7)
    ax.text(4*np.pi*s+.72, -.12, "$y$", va="top", ha="right"); ax.text(.12, 1.68, "$z$", va="center"); ax.text(*(2.55*ex), "$x$", ha="right", va="center")
    ax.plot(y*s, 1.15*np.sin(y), c=XANH); q = np.outer(1.35*np.sin(y), ex); ax.plot(y*s+q[:, 0], q[:, 1], c=DO)
    for v in np.arange(.4, 12.4, .55): ax.plot([v*s]*2, [0, 1.15*np.sin(v)], c=XANH, lw=.45); w = 1.35*np.sin(v)*ex; ax.plot([v*s, v*s+w[0]], [0, w[1]], c=DO, lw=.45)
    ax.text(5*np.pi/2*s+.05, 1.28, r"$\mathcal{E}$", color=XANH, ha="center", math_fontfamily="stix", fontsize=10); ax.text(5*np.pi/2*s-.95, -.72, r"$\mathbf{B}$", color=DO, ha="right", va="top"); mt(ax, (4*np.pi*s-1.2, .95), (4*np.pi*s-.2, .95), "k", 1.1); ax.text(4*np.pi*s-.7, 1.05, r"$\mathbf{k}$", ha="center")
    trong(ax, (-1.6, 4*np.pi*s+.9), (-1.4, 1.85)); luu(fig, "ch1/figEM.pdf")
def figLaser():
    fig, axs = plt.subplots(2, 3, figsize=(.80*RONG, .47*RONG)); Y = {1: 0, 2: 1.15, 3: 1.85}
    def khung(ax, t, muc, d, e):
        for m in muc: vach(ax, .55, Y[m], 1.7); ax.text(.45, Y[m], f"$E_{m}$", ha="right", va="center", fontsize=7.5)
        ax.add_patch(Circle((1.4, Y[e]), .095, fc=XANH, lw=0, zorder=5))
        if d: ax.add_patch(Circle((1.4, Y[d]), .085, fc="w", ec=XANH, lw=.9, zorder=4)); s = np.sign(Y[e]-Y[d]); mt(ax, (1.4, Y[d]+s*.12), (1.4, Y[e]-s*.12), "k", 1.0, 6)
        ax.text(-.25, 2.6, t, va="top", fontsize=7.5); trong(ax, (-.3, 3.5), (-.15, 2.6))
    A = axs.ravel(); f = lambda ax, x, y, s: ax.text(x, y, s, ha="center", va="top", fontsize=7, color=DO)
    khung(A[0], "(a) hấp thụ", (1, 2), 1, 2); song(A[0], (-.2, .62), (1.15, .62), n=4); f(A[0], .75, .46, r"$h\nu_{21}$"); khung(A[1], "(b) phát xạ tự phát", (1, 2), 2, 1); song(A[1], (1.6, .55), (2.95, .8), n=4); f(A[1], 2.75, .55, r"$h\nu_{21}$")
    khung(A[2], "(c) bơm", (1, 2, 3), 1, 3); song(A[2], (-.2, .62), (1.15, .62), n=7); f(A[2], .75, .46, r"$h\nu_{31}$"); khung(A[3], "(d) về mức giả bền", (1, 2, 3), 3, 2)
    khung(A[4], r"(e) photon tới", (1, 2, 3), None, 2); song(A[4], (-.2, .62), (1.15, .62), n=4); f(A[4], .75, .46, r"$h\nu_{21}$"); khung(A[5], "(f) phát xạ kích thích", (1, 2, 3), 2, 1); song(A[5], (1.6, .86), (2.95, .86), n=4); song(A[5], (1.6, .58), (2.95, .58), n=4); f(A[5], 2.75, .42, r"$h\nu_{21}$")
    luu(fig, "ch1/figLaser.pdf")
# Bỏ khỏi sách ở vòng 2 của hội đồng: figPhotonEmAb (trùng figLaser), figWkbAlpha (trùng figPhanRaAlpha ở chương 4).
def figPhotonEmAb():
    fig, axs = plt.subplots(1, 3, figsize=(.94*RONG, .36*RONG))
    def orb(ax, y, p, dam):
        al = .55 if dam else .16
        if p:
            for s, c in ((1, XANH), (-1, DO)): ax.add_patch(Ellipse((.45, y+s*.2), .26, .4, fc=c, alpha=al, lw=0))
        else: ax.add_patch(Circle((.45, y), .22, fc=XANH, alpha=al, lw=0))
    for ax, t, u in zip(axs, ("(a) hấp thụ", "(b) phát xạ tự phát", "(c) phát xạ kích thích"), (0, 1, 1)):
        vach(ax, .95, 1.6, 1.0); vach(ax, .95, 0, 1.0); orb(ax, 1.6, True, u == 0); orb(ax, 0, False, u == 1); ax.text(2.05, 1.6, r"$\psi_{21m}$", va="center", fontsize=8); ax.text(2.05, 0, r"$\psi_{100}$", va="center", fontsize=8)
        y0, y1 = (0, 1.6) if u == 0 else (1.6, 0); s = np.sign(y1-y0); mt(ax, (1.45, y0+s*.05), (1.45, y1-s*.03), "k", 1.1, 8); ax.text(-.1, 2.5, t, va="top"); trong(ax, (-.15, 3.05), (-.35, 2.55))
    song(axs[0], (0, .8), (1.3, .8)); song(axs[1], (1.65, .8), (2.95, .8)); song(axs[2], (0, .8), (1.3, .8)); song(axs[2], (1.65, .98), (2.95, .98)); song(axs[2], (1.65, .62), (2.95, .62)); luu(fig, "ch1/figPhotonEmAb.pdf")
def figPTselection():
    fig, ax = plt.subplots(figsize=(.44*RONG, .43*RONG)); y = {1: 0, 2: 2.0, 3: 3.0, 4: 3.7}
    for l in range(4):
        ax.text(l+.35, 4.02, "spdf"[l], ha="center")
        for n in range(l+1, 5): vach(ax, l, y[n], .7)
    for n in y: ax.text(-.12, y[n], f"$n={n}$", ha="right", va="center", fontsize=7.5)
    for (n, l), (m, k), x0, x1 in (((2, 1), (1, 0), .2, .55), ((3, 1), (1, 0), .08, .25), ((3, 0), (2, 1), .5, .10), ((3, 2), (2, 1), .1, .45), ((4, 3), (3, 2), .3, .55), ((4, 1), (3, 2), .55, .2)): mt(ax, (l+x0, y[n]), (k+x1, y[m]), DO, .9, 6)
    mt(ax, (.12, y[2]), (.12, y[1]), XAM, .9, 6, ls=(0, (3, 2))); ax.plot([.0, .24], [.9, 1.14], c=XAM, lw=1.1); ax.plot([.0, .24], [1.14, .9], c=XAM, lw=1.1)
    ax.text(2.85, .9, r"$\Delta l=\pm1$", color=DO, ha="center"); ax.text(-.95, 4.42, "(a)", va="bottom"); ax.set_xlim(-1.0, 3.75); ax.set_ylim(-.15, 4.75); ax.axis("off"); luu(fig, "ch1/figPTselection.pdf")
def figPTselection2():
    fig, ax = plt.subplots(figsize=(.40*RONG, .43*RONG)); ax.text(-1.2, 2.9, "(b)", va="bottom"); ax.text(-.35, 2.2, "$l=1$", ha="right", va="center", fontsize=8); ax.text(-.35, 0, "$l=0$", ha="right", va="center", fontsize=8)
    for i, m in enumerate(("−1", "0", "+1")): vach(ax, i*1.1, 2.2, .75); ax.text(i*1.1+.375, 2.32, f"$m={m}$".replace("−", "-"), ha="center", va="bottom", fontsize=8)
    vach(ax, 1.1, 0, .75); ax.text(1.475, -.12, "$m=0$", ha="center", va="top", fontsize=8)
    for x, z, c, t, tx in ((.375, 1.2, LUC, r"$\Delta m=+1$", .15), (1.475, 1.475, XANH, r"$\Delta m=0$", 1.475), (2.575, 1.75, DO, r"$\Delta m=-1$", 2.8)): mt(ax, (x, 2.2), (z, .03), c, 1.1, 7); ax.text(tx, 1.05, t, color=c, ha="center", va="center", fontsize=7.5, bbox=dict(fc="w", ec="none", pad=.8))
    ax.set_xlim(-1.25, 3.6); ax.set_ylim(-.5, 3.15); ax.axis("off"); luu(fig, "ch1/figPTselection2.pdf")
def figVarInWell():
    fig, ax = plt.subplots(1, 2, figsize=(.75*RONG, .32*RONG)); x = np.linspace(0, 1, 200); f = np.sqrt(30)*(x-x*x); g = np.sqrt(2)*np.sin(np.pi*x)
    for a, u, v, t, yl in ((ax[0], f, g, "(a)", r"$\psi\,\sqrt{L}$"), (ax[1], f*f, g*g, "(b)", r"$|\psi|^2L$")):
        a.plot(x, v, c=XANH, label="chính xác"); a.plot(x, u, c=DO, ls="--", label="hàm thử"); a.set_xlabel("$x/L$"); a.set_ylabel(yl); a.set_xlim(0, 1); a.set_ylim(0, None); a.set_xticks([0, .5, 1]); phay(a, "xy"); a.set_title(t, loc="left")
    ax[0].legend(loc="lower center"); luu(fig, "ch1/figVarInWell.pdf")
def figRadialFunctionsVariation():
    fig, ax = plt.subplots(1, 2, figsize=(.75*RONG, .33*RONG)); r = np.linspace(0, 3, 400)
    for Z, c, k in ((27/16, DO, "--"), (2, XANH, "-")):
        R = 2*Z**1.5*np.exp(-Z*r); t = r"$\zeta=%s$" % so(Z, 2 if Z < 2 else 0).replace(",", "{,}"); ax[0].plot(r, R, c=c, ls=k, label=t); ax[1].plot(r, r*r*R*R, c=c, ls=k)
    for a, yl, t in zip(ax, (r"$R\,a_0^{3/2}$", r"$P\,a_0$"), ("(a)", "(b)")): a.set_xlabel("$r/a_0$"); a.set_ylabel(yl); a.set_title(t, loc="left"); a.set_xlim(0, 3); a.set_ylim(0, None); a.set_xticks([0, 1, 2, 3])
    ax[1].set_yticks([0, .5, 1]); phay(ax[1], "y"); ax[0].legend(); luu(fig, "ch1/figRadialFunctionsVariation.pdf")
def figAiry():
    fig, ax = plt.subplots(figsize=(.62*RONG, .38*RONG)); z = np.linspace(-8, 3, 900); A, _, B, _ = airy(z); ax.axhline(0, c="k", lw=.5); ax.axvline(0, c=XAM, lw=.5, ls=(0, (3, 2)))
    ax.plot(z, A, c=XANH, label="$Ai(z)$"); m = B < 1.05; ax.plot(z[m], B[m], c=LUC, lw=1.0, label="$Bi(z)$")
    u = z[z < -.12]; ax.plot(u, np.sin(2/3*(-u)**1.5+np.pi/4)/np.sqrt(np.pi)/(-u)**.25, c=DO, ls="--", lw=1.1, label="tiệm cận của $Ai$"); u = z[z > .06]; y = np.exp(-2/3*u**1.5)/(2*np.sqrt(np.pi)*u**.25); ax.plot(u, y, c=DO, ls="--", lw=1.1)
    ax.set_ylim(-.62, 1.0); ax.set_xlim(-8, 3); ax.set_xlabel("$z$"); phay(ax, "y"); ax.legend(loc="upper left", ncols=3, bbox_to_anchor=(-.06, 1.18), columnspacing=1.0); luu(fig, "ch1/figAiry.pdf")
def figWkbAlpha():
    fig, ax = plt.subplots(figsize=(.76*RONG, .48*RONG)); a, K = 8.94, 8.78; k = 2*82*1.43996; b = k/K; r = np.linspace(a, 62, 400); V = k/r
    ax.plot([0, a, a], [-6, -6, V[0]], c="k"); ax.plot(r, V, c="k"); m = r < b; ax.fill_between(r[m], K, V[m], color=XANHN, lw=0); ax.axhline(0, c=XAM, lw=.5)
    ax.plot([0, 62], [K, K], c=DO, ls="--", lw=1); ax.text(61.5, K+.8, "$K=8{,}78$ MeV", color=DO, ha="right", va="bottom", fontsize=8)
    for x, t in ((a, "$a$"), (b, "$b$")): ax.plot([x, x], [0, K if x == b else 0], c=XAM, lw=.6, ls=(0, (3, 2))); ax.text(x+.4, -.8, t, va="top")
    ax.text(a+1.2, V[0], r"$E_c=26{,}4$ MeV", va="center", fontsize=8); ax.text(14.1, 10.6, "vùng cấm", ha="center", va="center", fontsize=7); ax.text(33, 11.8, r"$\frac{1}{4\pi\epsilon_0}\frac{2Ze^2}{r}$".replace("r}", "x}"), fontsize=9.5, va="bottom")
    q = np.linspace(.4, a-.3, 200); ax.plot(q, K+1.5*np.sin(q*2.9), c=XANH, lw=.9); q = np.linspace(b, 58, 300); ax.plot(q, K+.0-2.6+.55*np.sin((q-b)*2.9)*0 + 0*q, lw=0); ax.text(4.5, 3.2, "hạt\nnhân", ha="center", va="center", fontsize=7.5)
    ax.set_xlim(0, 62); ax.set_ylim(-7.5, 28.5); ax.set_xlabel("$x$ (fm)"); ax.set_ylabel("$V$ (MeV)"); luu(fig, "ch1/figWkbAlpha.pdf")
def figPTNmr():
    fig, ax = plt.subplots(1, 2, figsize=(.78*RONG, .34*RONG)); x = np.linspace(-6, 6, 500); ax[0].plot(x, 1/(1+x*x), c=XANH); ax[0].annotate("", (-1, .5), (1, .5), arrowprops=dict(arrowstyle="<->", lw=.8, color=DO, shrinkA=0, shrinkB=0)); ax[0].text(1.25, .5, r"$2\omega_1$", color=DO, va="center")
    ax[0].set_xlabel(r"$(\omega-\omega_0)/\omega_1$"); ax[0].set_ylabel(r"$P_\omega$"); t = np.linspace(0, 3, 500)
    for d, c, k in ((0, XANH, "-"), (1, DO, "--"), (2, LUC, ":")): w = np.sqrt(1+d*d); ax[1].plot(t, np.sin(w*np.pi*t/2)**2/(w*w), c=c, ls=k, label=f"{d}")
    ax[1].set_xticks([0, 1, 2, 3], ["0", r"$\pi$", r"$2\pi$", r"$3\pi$"]); ax[1].set_xlabel(r"$\omega_1t$"); ax[1].set_ylabel("$P(t)$"); ax[1].legend(title=r"$(\omega-\omega_0)/\omega_1$", ncols=3, loc="lower center", bbox_to_anchor=(.5, 1.0), title_fontsize=7.5, columnspacing=1.0)
    for a, s in zip(ax, ("(a)", "(b)")): a.set_ylim(0, 1.08); a.set_yticks([0, .5, 1]); phay(a, "y"); a.text(-.18, 1.04, s, transform=a.transAxes, va="bottom")
    luu(fig, "ch1/figPTNmr.pdf")
def figNmrSpinFlip():
    fig, ax = plt.subplots(figsize=(.76*RONG, .36*RONG))
    def spin(x, y, up, c):
        ax.add_patch(Circle((x, y), .2, fc=c, alpha=.35, ec=c, lw=.8)); s = 1 if up else -1; d = np.array([.17, .5*s]); mt(ax, np.array([x, y])-d, np.array([x, y])+d, c, 1.4)
        ax.add_patch(Ellipse((x, y+.5*s), .36, .1, fill=False, ec=XAM, lw=.6))
    for i, (x, t) in enumerate(((0, "(a) cân bằng"), (3.3, "(b) hấp thụ"), (6.6, "(c) hồi phục"))):
        vach(ax, x, .0, 2.0); vach(ax, x, 2.0, 2.0); ax.text(x-.1, 4.15, t, va="top")
        if i == 0: spin(x+1.0, .72, True, XANH); ax.annotate("", (x+1.75, 0), (x+1.75, 2.0), arrowprops=dict(arrowstyle="<->", lw=.7, shrinkA=0, shrinkB=0)); ax.text(x+1.66, 1.62, r"$\Delta E$", ha="right", va="center", fontsize=8)
        if i == 1: spin(x+1.5, 2.72-.04, False, DO); mt(ax, (x+1.0, .05), (x+1.0, 1.96), "k", 1.1); song(ax, (x-.55, .9), (x+.85, .9)); ax.text(x+.1, 1.12, r"$h\nu$", ha="center", color=DO, fontsize=8)
        if i == 2: spin(x+.45, .72, True, XANH); mt(ax, (x+1.0, 1.96), (x+1.0, .05), "k", 1.1); mt(ax, (x+1.15, 1.0), (x+1.75, 1.0), VANG, 2.2, 9); ax.text(x+1.85, 1.0, "nhiệt cho\nmôi trường", va="center", fontsize=7, linespacing=1.15)
    mt(ax, (-.55, .1), (-.55, 1.7), XAM, 1.2); ax.text(-.65, .9, r"$\mathbf{B}_0$", ha="right", va="center", color=XAM)
    trong(ax, (-1.3, 10.6), (-.12, 4.2)); luu(fig, "ch1/figNmrSpinFlip.pdf")
def figTuoiTho():
    fig, ax = plt.subplots(figsize=(.84*RONG, .40*RONG)); D = [(1.595e-9, "hydrogen 2p", 1, XANH), (.1215, "hydrogen 2s", 1, XANH), (118, r"strontium $^3$P$_0$", -1, XANH), (3.49e14, "hydrogen, vạch 21 cm", 1, XANH), (2.95e-7, r"$^{212}$Po", -1, DO), (1.2e7, r"$^{210}$Po", -1, DO), (4.43e17, r"$^{232}$Th", -1, DO), (1.6e-11, "nguyên tử\nRutherford", -1, XAM)]
    ax.axhline(0, c="k", lw=.8); ax.set_xscale("log"); ax.set_xlim(1e-12, 1e20); ax.set_ylim(-1.5, 1.5); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    H = {"hydrogen 2p": .55, "hydrogen 2s": .55, "hydrogen, vạch 21 cm": .55, r"strontium $^3$P$_0$": .95, r"$^{212}$Po": .5, r"$^{210}$Po": .5, r"$^{232}$Th": .5, "nguyên tử\nRutherford": .5}
    for x, t, s, c in D: ax.plot([x, x], [0, s*H[t]], c=c, lw=.7); ax.plot(x, 0, "o" if c == XANH else ("s" if c == DO else "D"), c=c, ms=4.5, zorder=5); ax.text(x*(12 if "21" in t and "cm" in t else 1), s*(H[t]+.06), t, ha="right" if "cm" in t else "center", va="bottom" if s > 0 else "top", fontsize=7.5, color=c)
    ax.axvline(4.35e17, c=XAM, lw=.7, ls=(0, (3, 2)), ymin=.5, ymax=.90); ax.text(4.35e17, 1.27, "tuổi vũ trụ", ha="center", va="bottom", fontsize=7.5, color=XAM)
    ax.set_xticks([1e-9, 1e-6, 1e-3, 1, 1e3, 1e6, 1e9, 1e12, 1e15, 1e18]); ax.minorticks_off(); ax.set_xlabel("Thời gian sống hoặc chu kì bán rã (s)"); luu(fig, "ch1/figTuoiTho.pdf")
if __name__ == "__main__":
    F = {k: v for k, v in globals().items() if k.startswith("fig") and callable(v)}
    for k in sys.argv[1:] or [f for f in F if f not in ("figPhotonEmAb", "figWkbAlpha")]: F[k]()
