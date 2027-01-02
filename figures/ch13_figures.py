"""Hình chương 13 (Thực tại lượng tử và các vấn đề mở). Chạy: python3 ch13_figures.py [tên hàm...]"""
import sys
from figure_style import *
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
from scipy.integrate import solve_ivp
from scipy.special import fresnel
from scipy.stats import norm
from ch12_figures import mt, trong
HB, G, U = 1.054571817e-34, 6.6743e-11, 1.66054e-27


def figQuyDaoBohm():
    # đơn vị: độ rộng ban đầu của mỗi bó sóng s = 1, hbar/m = 1, hai khe ở +-c
    c, T = 6.0, 14.0; p = lambda x, t: np.exp(-(x-c)**2/(4*(1+.5j*t)))+np.exp(-(x+c)**2/(4*(1+.5j*t)))
    def v(t, x): w = 1+.5j*t; A = np.exp(-(x-c)**2/(4*w)); B = np.exp(-(x+c)**2/(4*w)); return np.imag(-((x-c)*A+(x+c)*B)/(2*w)/(A+B))
    q = norm.ppf((np.arange(22)+.5)/22); x0 = np.r_[c+q, -c-q]; t = np.linspace(0, T, 500)
    r = solve_ivp(v, (0, T), x0, t_eval=t, rtol=1e-8, atol=1e-10)
    f, (a, b) = plt.subplots(1, 2, figsize=(.68*RONG, .42*RONG), gridspec_kw=dict(width_ratios=[4.2, 1], wspace=.02), sharey=True)
    for i, y in enumerate(r.y): a.plot(t, y, color=XANH if i < 22 else DO, lw=.55)
    a.plot([0, 0], [-c-1.9, -18], color="k", lw=2.5); a.plot([0, 0], [c+1.9, 18], color="k", lw=2.5); a.plot([0, 0], [-c+1.9, c-1.9], color="k", lw=2.5)
    a.axhline(0, color=XAM, lw=.7, ls=(0, (4, 2)), zorder=0); a.set_xlim(-.25, T); a.set_ylim(-18, 18); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("khoảng cách từ hai khe", loc="center"); a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
    y = np.linspace(-18, 18, 800); g = abs(p(y, T))**2; b.plot(g, y, color="k", lw=1); b.fill_betweenx(y, 0, g, color=XANHN, lw=0); b.set_xlim(0, g.max()*1.05); b.set_xticks([]); b.set_xlabel(r"$|\psi|^2$"); b.tick_params(left=False); b.spines["bottom"].set_visible(False); luu(f, "ch1/figQuyDaoBohm.pdf")

def figSuySup():
    f, a = plt.subplots(figsize=(.63*RONG, .47*RONG)); m = np.logspace(-27, 0, 400); R = (3*m/(4*np.pi*2000))**(1/3); gr = U/m/1e-16; dp = HB*R/G/m**2
    a.plot(m, gr, color=XANH); a.plot(m, dp, color=DO, ls=(0, (5, 2))); a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(1e-27, 1e-3); a.set_ylim(1e-14, 1e20)
    t_, d_ = np.maximum(gr, dp), np.minimum(gr, dp); a.fill_between(m, t_, 1e20, color="#E4E4E4", lw=0, zorder=0); a.fill_between(m, dp, gr, where=dp < gr, facecolor="#FBEDE9", edgecolor=DON, hatch="////", lw=0, zorder=0)
    a.legend(handles=[Rectangle((0, 0), 1, 1, fc="#E4E4E4", label="loại cả hai mô hình"), Rectangle((0, 0), 1, 1, facecolor="#FBEDE9", edgecolor=DON, hatch="////", lw=0, label="chỉ loại Diósi–Penrose")], loc="lower center", bbox_to_anchor=(.46, 1.0), ncol=2, borderaxespad=.2, handlelength=1.3, columnspacing=1)
    a.text(8e-20, 4e8, "GRW", color=XANH, ha="left", va="bottom", rotation=0); a.text(8e-14, 2e-9, "Diósi–Penrose", color=DO, ha="right", va="top"); a.text(1.1e-21, 6e-4, "Na", fontsize=8, ha="left", va="center"); a.text(1.5e-18, 2e1, "đề xuất", fontsize=7.5, ha="right", va="center"); a.plot([2e-18, 5e-15], [2e1, 3.2], color="k", lw=.6)
    a.plot([1.72e5*U], [.0123], "o", color="k", ms=4.5); a.plot([1e-14], [2.5], "s", mfc="w", mec="k", ms=4.5, zorder=5)
    a.plot([1e-27, 2e-26], [3.156e7]*2, color=XAM, lw=.8); a.text(3e-26, 3.156e7, "1 năm", fontsize=7.5, va="center", color="#555"); a.set_xlabel("khối lượng (kg)"); a.set_ylabel("thời gian (s)"); a.set_xticks([1e-25, 1e-20, 1e-15, 1e-10, 1e-5]); a.set_yticks([1e-10, 1, 1e10, 1e20]); a.minorticks_off(); luu(f, "ch1/figSuySup.pdf")

def figHapDan():
    f, (a, b) = plt.subplots(1, 2, figsize=(1.0*RONG, .38*RONG), gridspec_kw=dict(width_ratios=[1.35, 1])); trong(a, (-3.95, 3.95), (-1.95, 2.0)); D, d = 2.5/2, 4.5/2
    for c, k in ((-d, XANH), (d, DO)):
        for s, n in ((-1, "L"), (1, "R")): a.add_patch(Circle((c+s*D, 0), .27, fc=k, ec="k", lw=.8, alpha=.75)); a.text(c+s*D, .42, n, ha="center", va="bottom", fontsize=8.5)
        a.plot([c-D+.32, c+D-.32], [0, 0], color=k, lw=.9, ls=(0, (2, 2))); a.plot([c, c], [-.14, .14], color="k", lw=.9)
    mt(a, (-d, 1.35), (d, 1.35), "k", .8, 7, "<|-|>"); a.text(0, 1.42, r"$d$", ha="center", va="bottom"); mt(a, (-d-D, -.75), (-d+D, -.75), "k", .8, 7, "<|-|>"); a.text(-d, -.85, r"$\Delta$", ha="center", va="top"); mt(a, (-d+D, -.75), (d-D, -.75), "k", .8, 7, "<|-|>"); a.text(0, -.85, r"$d-\Delta$", ha="center", va="top")
    for c in (-d, d): a.plot([c, c], [.22, 1.5], color=XAM, lw=.6, ls=(0, (1, 2)))
    t = np.linspace(0, 50, 400); p = lambda r, t: G*1e-28*t/HB/r; th = lambda t: p(200e-6, t)+p(700e-6, t)-2*p(450e-6, t); b.plot(t, abs(np.sin(th(t)/2)), color=XANH); b.plot([2.5], [np.sin(th(2.5)/2)], "o", color=DO, ms=5, zorder=5); b.set_xlabel("thời gian (s)"); b.set_ylabel("mức độ vướng"); b.set_ylim(0, 1.04); b.set_xlim(0, 50); b.set_yticks([0, .5, 1]); phay(b, "y"); print(th(2.5), np.sin(th(2.5)/2))
    for x, t in ((a, "(a)"), (b, "(b)")): x.text(0, 1.05, t, transform=x.transAxes, ha="left", va="bottom", fontsize=9)
    luu(f, "ch1/figHapDan.pdf")

def figBaoLau():
    N = 3.156e7; bx, xn, mt_, ql = ("phát xạ", "o", XANH), ("xuyên ngầm", "s", DO), ("môi trường", "^", NAU), ("giới hạn đo", ">", "k")
    D = [("hạt bụi ở hai vị trí, trong không khí", 1e-18, mt_), ("nguyên tử theo cơ học cổ điển", 1.6e-11, bx), ("hydrogen, trạng thái 2p", 1.6e-9, bx), ("$^{212}$Po", 2.9e-7, xn), ("qubit siêu dẫn", 1e-4, mt_), ("hydrogen, trạng thái 2s", .12, bx), ("strontium, trạng thái đồng hồ", 118, bx), ("hydrogen, vạch 21 cm", 1.1e7*N, bx), ("Mặt Trời", 1e10*N, xn), ("$^{232}$Th", 1.4e10*N, xn), ("proton", 2.4e34*N, ql)]
    f, a = plt.subplots(figsize=(.84*RONG, .5*RONG)); n = len(D)
    for i, (t, v, (l, s, c)) in enumerate(D):
        y = n-1-i; a.plot([1e-20, v], [y, y], color="#CCCCCC", lw=.7, zorder=1); a.plot([v], [y], s, color=c, ms=5.5, zorder=4)
    mt(a, (2.4e34*N*4, 0), (1e48, 0), "k", .9, 7); a.plot([1e-20, 3e44], [-1, -1], color=XANH, lw=1.2); mt(a, (1e44, -1), (1e48, -1), XANH, 1.2, 8)
    a.set_yticks(range(-1, n)); a.set_yticklabels(["hydrogen, trạng thái 1s"]+[d[0] for d in D][::-1]); a.set_xscale("log"); a.set_xlim(1e-20, 1.5e48); a.set_ylim(-1.6, n-.4); a.tick_params(axis="y", length=0); a.set_xticks([1e-15, 1, 1e15, 1e30, 1e45]); a.minorticks_off(); a.set_xlabel("thời gian (s)")
    a.axvline(4.35e17, color="#888", lw=.9, ls=(0, (4, 2)), zorder=0); a.text(4e18, n-1.0, "tuổi vũ trụ", fontsize=7.5, ha="left", va="center", color="#444")
    for l, s, c in (bx, xn, mt_, ql): a.plot([], [], s, color=c, ms=5, label=l)
    a.legend(loc="upper right", bbox_to_anchor=(1.0, .84), fontsize=7.5, handletextpad=.3, labelspacing=.4); luu(f, "ch1/figBaoLau.pdf")
def figPhotonTopo():
    """(a) Sợi quang cuộn theo đường xoắn ốc, (b) mặt cầu các hướng của vector sóng: độ cong Berry hướng ra ngoài và góc khối mà hướng truyền quét qua."""
    import ch05_hybridization as h
    f = plt.figure(figsize=(4.5, 1.95), layout="none"); XA, DO_, X_ = "#1F6C9E", "#B5121B", "#8A8A8A"; goc = np.radians(52)
    # (a) đường xoắn ốc quanh trục z, tiếp tuyến luôn nghiêng góc 52 độ so với trục
    ax, sang = h.o_hinh(f, [-.02, -.12, .54, 1.24], (16, -60), 1.22, f=.8)
    t = np.linspace(0, 2.5*np.pi, 110)
    k = .42; r_ = lambda t: np.array([k*np.cos(t), k*np.sin(t), k/np.tan(goc)*(t-1.35*np.pi)]); D = np.array([r_(q) for q in t])
    ong = [(h.thanh(D[i], D[i+1]+(D[i+1]-D[i])*.15, .045), X_) for i in range(len(D)-1)]
    mui = []
    for q in np.linspace(0, 2.5*np.pi, 6):
        e = np.array([-np.sin(q)*np.sin(goc), np.cos(q)*np.sin(goc), np.cos(goc)]); p = r_(q); mui += [(h.thanh(p, p+.46*e, .028), XA), (h.non(p+.44*e, e, .085, .2), XA)]
    h.khoi_chung(ax, ong+mui, sang, zorder=6)
    # (b) mặt cầu hướng
    ax, sang = h.o_hinh(f, [.48, -.12, .54, 1.24], (16, -60), 1.22, f=.8); S = .78
    th, ph = np.meshgrid(np.linspace(0, np.pi, 50), np.linspace(0, 2*np.pi, 73), indexing="ij"); m = lambda th, ph, S: np.stack([S*np.sin(th)*np.cos(ph), S*np.sin(th)*np.sin(ph), S*np.cos(th)], -1)
    cac = [(h.luoi_tam_giac(m(th, ph, S)), "#9FB4C2")]; th2, ph2 = np.meshgrid(np.linspace(0, goc, 20), np.linspace(0, 2*np.pi, 73), indexing="ij"); cac.append((h.luoi_tam_giac(m(th2, ph2, S*1.012)), DO_))
    for a, n in ((0, 1), (40, 6), (90, 8), (135, 6)):
        for q in np.arange(n)*2*np.pi/n+.3:
            e = m(np.radians(a), q, 1.); cac += [(h.thanh(S*e, (S+.26)*e, .016), XA), (h.non((S+.24)*e, e, .055, .14), XA)]
    h.khoi_chung(ax, cac, sang, zorder=6)
    ax.text(.18, 0, 1.06, r"$\mathbf{k}$", fontsize=9, color=XA, zorder=40)
    f.text(.01, .93, "(a)", fontsize=8.5); f.text(.51, .93, "(b)", fontsize=8.5)
    luu(f, "ch1/figPhotonTopo.pdf", dpi=400)
H = [figPhotonTopo, figQuyDaoBohm, figSuySup, figHapDan, figBaoLau]
if __name__ == "__main__":
    for h in H:
        if len(sys.argv) == 1 or h.__name__ in sys.argv[1:]: h()
