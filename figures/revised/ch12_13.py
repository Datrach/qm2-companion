"""Hình của chương 12, 13 vẽ mới hoặc vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
import sys
from figure_style import *
import figure_style
from pathlib import Path
figure_style.RA = figure_style.RA/"ch1"
from ch12_figures import mt, trong
from matplotlib.patches import Rectangle, Circle, Ellipse, Polygon


def _transmon(EC=.25, tl=50, N=40):
    n = np.arange(-N, N+1); H = np.diag(4*EC*n**2.)-.5*EC*tl*(np.eye(2*N+1, k=1)+np.eye(2*N+1, k=-1))
    return np.linalg.eigvalsh(H)[:5]+EC*tl      # tính từ đáy thế năng, đơn vị GHz

def figTransmon():
    EC, EJ = .25, 12.5; w = np.sqrt(8*EJ*EC); E = _transmon(); print("transmon", E, np.diff(E), "LC", w)
    f, (a, b) = plt.subplots(1, 2, figsize=(.86*RONG, .4*RONG), sharey=True); x = np.linspace(-np.pi, np.pi, 500)
    a.plot(x, EJ*x**2/2, color=XANH); b.plot(x, EJ*(1-np.cos(x)), color=XANH)
    b.plot(x, EJ*x**2/2, color="#AFC6D6", lw=.9, zorder=0)
    La = w*(np.arange(4)+.5)
    for i, e in enumerate(La): X = np.sqrt(2*e/EJ); a.plot([-X, X], [e, e], color="k" if i < 2 else XAM, lw=1.1); a.text(-X-.14, e, str(i), ha="right", va="center", fontsize=7.5)
    for i, e in enumerate(E[:4]): X = np.arccos(1-e/EJ); b.plot([-X, X], [e, e], color="k" if i < 2 else XAM, lw=1.1); b.text(-X-.14, e, str(i), ha="right", va="center", fontsize=7.5)
    for c, L in ((a, La), (b, E)):
        for i in range(3):
            mt(c, (.0, L[i]), (.0, L[i+1]), DO, 1, 6, "<|-|>"); c.text(.1, (L[i]+L[i+1])/2, so(L[i+1]-L[i], 2), ha="left", va="center", fontsize=7.5, color=DO)
    for c, t in ((a, "(a)"), (b, "(b)")):
        c.set_xlim(-np.pi, np.pi); c.set_ylim(0, 26.5); c.set_xticks([-np.pi, 0, np.pi]); c.set_xticklabels(["−π", "0", "π"]); c.set_yticks([0, 10, 20]); c.set_xlabel(r"$\varphi$", labelpad=1); c.set_title(t, loc="left", fontsize=8)
    a.set_ylabel("năng lượng$/h$ (GHz)"); luu(f, "figTransmon.pdf")

def figBB84():
    f, (a, b) = plt.subplots(1, 2, figsize=(.96*RONG, .42*RONG), gridspec_kw=dict(width_ratios=[1.5, 1])); trong(a, (-.9, 9.1), (-3.6, 2.9))
    for x, t, c in ((.3, "An", XANH), (7.9, "Bích", XANH)): a.add_patch(Rectangle((x-.95, -.65), 1.9, 1.3, fc="#DCE9F2", ec="k", lw=1)); a.text(x, 0, t, ha="center", va="center")
    a.add_patch(Rectangle((3.25, -.5), 1.7, 1.0, fc=DON, ec=DO, lw=1)); a.text(4.1, 0, "Cường", ha="center", va="center", color="k")
    for p, q in ((1.25, 3.25), (4.95, 6.95)): mt(a, (p, 0), (q, 0), DO, 1.3, 8)
    a.text(4.1, -.92, "kênh lượng tử", ha="center", va="center", fontsize=8, color=DO)
    a.plot([.3, .3, 7.9, 7.9], [.65, 1.45, 1.45, .65], color="k", lw=1); a.text(4.1, 1.9, "kênh cổ điển (công khai)", ha="center", va="center", fontsize=8)
    for g, n, x in ((90, "0", .9), (0, "1", 2.7), (-45, "0", 5.5), (45, "1", 7.3)):
        q = np.radians(g); d = .55*np.array([np.cos(q), np.sin(q)]); mt(a, (x-d[0], -2.0-d[1]), (x+d[0], -2.0+d[1]), "k", 1.1, 7, "<|-|>"); a.text(x, -2.95, n, ha="center", va="center", fontsize=8.5)
    a.text(1.8, -3.5, "cơ sở $+$", ha="center", va="center", fontsize=8); a.text(6.4, -3.5, r"cơ sở $\times$", ha="center", va="center", fontsize=8); a.set_title("(a)", loc="left")
    Q = np.linspace(1e-6, .28, 600); h = -Q*np.log2(Q)-(1-Q)*np.log2(1-Q); r = 1-2*h; b.plot(100*Q, np.maximum(r, 0), color=XANH); b.fill_between(100*Q, 0, np.maximum(r, 0), color=XANHN, alpha=.6, lw=0); b.plot([11.0], [0], "o", color=DO, ms=4.5, clip_on=False, zorder=6); b.text(11.6, .07, "11%", color=DO, fontsize=8, ha="left"); b.plot([25], [0], "s", color="k", ms=4.5, clip_on=False, zorder=6); b.text(25, .07, "nghe lén\nmọi photon", fontsize=7.5, ha="center", va="bottom")
    b.set_xlim(0, 31); b.set_ylim(0, 1.02); b.set_xlabel("tỉ lệ sai $Q$ (%)"); b.set_ylabel("tỉ lệ khoá bí mật $r$"); b.set_yticks([0, .5, 1]); phay(b, "y"); b.set_xticks([0, 10, 20, 30]); b.set_title("(b)", loc="left"); luu(f, "figBB84.pdf")

def figBaMenhDe():
    f, a = plt.subplots(figsize=(1.0*RONG, .52*RONG)); trong(a, (-6.1, 6.1), (-2.95, 3.4))
    R = 2.15; P = [(R*np.cos(np.radians(g)), R*np.sin(np.radians(g))) for g in (90, 210, 330)]      # tam giác đều
    a.add_patch(Polygon(P, closed=True, fc="none", ec="k", lw=1.1, zorder=1)); a.text(0, 0, "không thể\ncùng đúng", ha="center", va="center", fontsize=8.5)
    for (x, y), n, c in zip(P, "123", (XANH, DO, LUC)): a.add_patch(Circle((x, y), .36, fc="w", ec=c, lw=1.5, zorder=4)); a.text(x, y-.02, n, ha="center", va="center", color=c, zorder=5, fontsize=9)
    (x1, y1), (x2, y2), (x3, y3) = P
    a.text(-.55, y1+.35, "Hàm sóng mô tả\nđầy đủ trạng thái", ha="right", va="center", fontsize=8.5, color=XANH)
    a.text(x2, y2-.57, "Phương trình\ntuyến tính", ha="center", va="top", fontsize=8.5, color=DO); a.text(x3, y3-.57, "Một kết quả\nxác định", ha="center", va="top", fontsize=8.5, color=LUC)
    mt(a, (.5, y1+.12), (1.6, y1+.35), XANH, 1.1, 8); a.text(1.75, y1+.4, "Bohm,\nCopenhagen, QBism", ha="left", va="center", fontsize=8.5)
    mt(a, (x2-.5, y2), (x2-1.4, y2), DO, 1.1, 8); a.text(x2-1.5, y2, "GRW,\nDiósi–Penrose", ha="right", va="center", fontsize=8.5)
    mt(a, (x3+.5, y3), (x3+1.4, y3), LUC, 1.1, 8); a.text(x3+1.5, y3, "đa thế giới", ha="left", va="center", fontsize=8.5); luu(f, "figBaMenhDe.pdf")

def figSoNhanh():
    from scipy.stats import binom
    k = np.arange(101); d, w = binom.pmf(k, 100, .5), binom.pmf(k, 100, .9); print("P(k>=80)", d[80:].sum(), w[80:].sum(), d.max(), w.max())
    f, a = plt.subplots(figsize=(.7*RONG, .37*RONG)); a.bar(k, d, .8, color="#A8A8A8", lw=0); a.bar(k, w, .8, color=XANH, lw=0)
    a.text(50, .087, "tỉ lệ số nhánh", ha="center", va="bottom", fontsize=8, color="#444"); a.text(83.5, .118, "tổng trọng số", ha="right", va="bottom", fontsize=8, color=XANH)
    a.set_xlim(0, 101); a.set_ylim(0, .148); a.set_xticks([0, 25, 50, 75, 90, 100]); a.set_yticks([0, .05, .1]); phay(a, "y", 2); a.set_xlabel("số lần có kết quả thứ nhất trong 100 lần đo"); a.set_ylabel("tỉ lệ"); luu(f, "figSoNhanh.pdf")

def figPhotonTopo():
    """(a) Sợi quang xoắn ốc, mũi tên là k. (b) Mặt cầu các hướng của k. Vẽ hai chiều, chiếu song song."""
    g = np.radians(52); u = np.radians(18)           # góc giữa k và trục, góc nhìn từ trên xuống
    pr = lambda v: np.array([v[1], v[2]*np.cos(u)-v[0]*np.sin(u)]); sau = lambda v: v[0]*np.cos(u)+v[2]*np.sin(u)
    f, (a, b) = plt.subplots(1, 2, figsize=(.84*RONG, .44*RONG), gridspec_kw=dict(width_ratios=[1, 1.15])); trong(a, (-1.5, 1.6), (-1.85, 2.2)); trong(b, (-1.85, 1.95), (-1.75, 1.75))
    R, T = .46, 1.75*np.pi; r = lambda t: np.array([R*np.cos(t), R*np.sin(t), R/np.tan(g)*(t-T)]); t = np.linspace(.25*np.pi, 3.25*np.pi, 900); Q = np.array([pr(r(q)) for q in t])
    a.plot([0, 0], [-1.72, 1.72], color="#AAAAAA", lw=.8, zorder=0)
    for lo in (False, True):                          # phần khuất trước, phần gần sau
        m = np.cos(t) > 0 if lo else np.cos(t) <= 0
        i = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0]))
        for s, e in zip(i[::2], i[1::2]):
            z = 4 if lo else 1; a.plot(*Q[max(s-1, 0):e+1].T, color="#555555", lw=4.6, zorder=z, solid_capstyle="butt"); a.plot(*Q[max(s-1, 0):e+1].T, color="#D5D5D5", lw=3.2, zorder=z+.1, solid_capstyle="butt")
    for q in np.pi*np.array([.3, .85, 1.4, 1.95, 2.5, 3.05]):
        e = np.array([-np.sin(q)*np.sin(g), np.cos(q)*np.sin(g), np.cos(g)]); p = r(q); z = 6 if np.cos(q) > -.4 else 3
        mt(a, pr(p), pr(p+.78*e), XANH, 1.5, 9, zorder=z)
    e = np.array([0, np.sin(g), np.cos(g)]); q = 1.95*np.pi; e = np.array([-np.sin(q)*np.sin(g), np.cos(q)*np.sin(g), np.cos(g)]); a.text(*(pr(r(q)+.78*e)+np.array([.08, .02])), r"$\mathbf{k}$", color=XANH, ha="left", va="center", fontsize=9.5)
    # (b)
    b.add_patch(Circle((0, 0), 1, fc="#E6EEF3", ec="k", lw=1, zorder=2)); ph = np.linspace(0, 2*np.pi, 400)
    C = np.array([pr((np.sin(g)*np.cos(p), np.sin(g)*np.sin(p), np.cos(g))) for p in ph]); S = np.array([sau((np.sin(g)*np.cos(p), np.sin(g)*np.sin(p), np.cos(g))) for p in ph])
    # chỏm cầu: đường mép phía trước nối với cung của đường bao mặt cầu
    th = np.arctan2(C[:, 1], C[:, 0]); truoc = S > 0; y0 = C[~truoc] if (~truoc).any() else None
    if y0 is None: vung = C
    else:
        j = np.flatnonzero(truoc); A = C[j[np.argsort(ph[j] - 2*np.pi*(ph[j] > np.pi))]]; t1, t2 = np.arctan2(*A[-1][::-1]), np.arctan2(*A[0][::-1]); cung = np.linspace(t1, t2, 100); vung = np.r_[A, np.c_[np.cos(cung), np.sin(cung)]]
    b.add_patch(Polygon(vung, closed=True, fc=DON, ec="none", zorder=2.5)); A = C if y0 is None else A; b.plot(*A.T, color=DO, lw=1.6, zorder=4)
    xd = np.array([pr((np.cos(p), np.sin(p), 0)) for p in np.linspace(-np.pi/2, np.pi/2, 100)]); b.plot(*xd.T, color="#8FA5B3", lw=.8, zorder=3)
    b.add_patch(Circle((0, 0), 1, fc="none", ec="k", lw=1, zorder=4.5))
    for q in np.radians(np.arange(0, 360, 36)+18): d = np.array([np.cos(q), np.sin(q)]); mt(b, 1.03*d, 1.5*d, NAU, 1.2, 8, zorder=5)
    b.text(1.62*np.cos(np.radians(18)), 1.5*np.sin(np.radians(18))+.02, r"$\mathbf{F}$", color=NAU, ha="left", va="center", fontsize=9.5); b.text(0, .6, r"$\Omega$", ha="center", va="center", fontsize=10, zorder=6)
    mt(b, (0, 0), pr(np.array([np.sin(g)*np.cos(.75), np.sin(g)*np.sin(.75), np.cos(g)])), XANH, 1.5, 9, zorder=6); b.text(.2, .02, r"$\mathbf{k}$", color=XANH, fontsize=9.5, ha="left", va="center", zorder=6); b.plot([0], [0], "o", color="k", ms=2.5, zorder=7)
    for c, s in ((a, "(a)"), (b, "(b)")): c.set_title(s, loc="left", fontsize=8.5)
    luu(f, "figPhotonTopo.pdf")

def figQuyDaoBohm():
    from scipy.integrate import solve_ivp
    from scipy.stats import norm
    c, T = 6.0, 14.0; p = lambda x, t: np.exp(-(x-c)**2/(4*(1+.5j*t)))+np.exp(-(x+c)**2/(4*(1+.5j*t)))
    def v(t, x): w = 1+.5j*t; A = np.exp(-(x-c)**2/(4*w)); B = np.exp(-(x+c)**2/(4*w)); return np.imag(-((x-c)*A+(x+c)*B)/(2*w)/(A+B))
    q = norm.ppf((np.arange(22)+.5)/22); x0 = np.r_[c+q, -c-q]; t = np.linspace(0, T, 500)
    r = solve_ivp(v, (0, T), x0, t_eval=t, rtol=1e-8, atol=1e-10)
    f, (a, b) = plt.subplots(1, 2, figsize=(.72*RONG, .42*RONG), gridspec_kw=dict(width_ratios=[4.2, 1], wspace=.02), sharey=True)
    for i, y in enumerate(r.y): a.plot(t, y, color=XANH if i < 22 else DO, lw=.55)
    a.plot([0, 0], [-c-1.9, -18], color="k", lw=2.5); a.plot([0, 0], [c+1.9, 18], color="k", lw=2.5); a.plot([0, 0], [-c+1.9, c-1.9], color="k", lw=2.5)
    a.axhline(0, color="k", lw=.8, zorder=0); a.set_xlim(-.25, T); a.set_ylim(-18, 18); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("khoảng cách từ hai khe", loc="center"); a.set_ylabel("vị trí"); a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
    y = np.linspace(-18, 18, 800); g = abs(p(y, T))**2; b.plot(g, y, color="k", lw=1); b.fill_betweenx(y, 0, g, color=XANHN, lw=0); b.set_xlim(0, g.max()*1.05); b.set_xticks([]); b.set_xlabel(r"$|\psi|^2$"); b.tick_params(left=False); b.spines["bottom"].set_visible(False); luu(f, "figQuyDaoBohm.pdf")

def figBaoLau():
    N = 3.156e7; bx, xn, mt_, ql = ("phát xạ", "o", XANH), ("xuyên ngầm", "s", DO), ("môi trường", "^", NAU), ("giới hạn đo", ">", "k")
    D = [("hạt bụi ở hai vị trí, trong không khí", 1e-18, mt_), ("nguyên tử theo cơ học cổ điển", 1.6e-11, bx), ("hydrogen, trạng thái 2p", 1.6e-9, bx), ("polonium 212", 2.9e-7, xn), ("qubit siêu dẫn", 1e-4, mt_), ("hydrogen, trạng thái 2s", .12, bx), ("strontium, trạng thái đồng hồ", 118, bx), ("hydrogen, vạch 21 cm", 1.1e7*N, bx), ("Mặt Trời", 1e10*N, xn), ("thorium 232", 1.4e10*N, xn), ("proton", 2.4e34*N, ql)]
    f, a = plt.subplots(figsize=(.84*RONG, .5*RONG)); n = len(D)
    for i, (t, v, (l, s, c)) in enumerate(D):
        y = n-1-i; a.plot([1e-20, v], [y, y], color="#CCCCCC", lw=.7, zorder=1); a.plot([v], [y], s, color=c, ms=5.5, zorder=4)
    mt(a, (2.4e34*N*4, 0), (1e48, 0), "k", .9, 7); a.plot([1e-20, 3e44], [-1, -1], color=XANH, lw=1.2); mt(a, (1e44, -1), (1e48, -1), XANH, 1.2, 8)
    a.set_yticks(range(-1, n)); a.set_yticklabels(["hydrogen, trạng thái 1s"]+[d[0] for d in D][::-1]); a.set_xscale("log"); a.set_xlim(1e-20, 1.5e48); a.set_ylim(-1.6, n-.4); a.tick_params(axis="y", length=0); a.set_xticks([1e-15, 1, 1e15, 1e30, 1e45]); a.minorticks_off(); a.set_xlabel("thời gian (s)")
    a.axvline(4.35e17, color="#777", lw=.9, zorder=0); a.text(4e18, n-1.0, "tuổi vũ trụ", fontsize=7.5, ha="left", va="center", color="#444")
    for l, s, c in (bx, xn, mt_, ql): a.plot([], [], s, color=c, ms=5, label=l)
    a.legend(loc="upper right", bbox_to_anchor=(1.0, .84), fontsize=7.5, handletextpad=.3, labelspacing=.4); luu(f, "figBaoLau.pdf")

for h in [figTransmon, figBB84, figBaMenhDe, figSoNhanh, figPhotonTopo, figQuyDaoBohm, figBaoLau]: h()
