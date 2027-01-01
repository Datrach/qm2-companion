"""Các hình tính bằng Python cho chương 1 và chương 2: mức năng lượng, xoắn ốc, thời gian sống, nguyên lí tương ứng, tán xạ alpha."""
from figure_style import *
from scipy import constants as C
from matplotlib.lines import Line2D
R, c, e, me, e0, h = C.Rydberg, C.c, C.e, C.m_e, C.epsilon_0, C.h
a0 = C.physical_constants["Bohr radius"][0]; RH = R/(1+me/C.m_p)

def mau_song(l):
    """Màu gần đúng của ánh sáng bước sóng l (nm)."""
    if l < 380 or l > 750: return (0, 0, 0)
    if l < 440: r, g, b = -(l-440)/60, 0, 1
    elif l < 490: r, g, b = 0, (l-440)/50, 1
    elif l < 510: r, g, b = 0, 1, -(l-510)/20
    elif l < 580: r, g, b = (l-510)/70, 1, 0
    elif l < 645: r, g, b = 1, -(l-645)/65, 0
    else: r, g, b = 1, 0, 0
    s = .35+.65*(l-380)/40 if l < 420 else (.35+.65*(750-l)/50 if l > 700 else 1)
    return tuple((s*v)**.8 for v in (r, g, b))

def muc_nang_luong():
    fig = plt.figure(figsize=(3.4, 2.95)); g = fig.add_gridspec(3, 1, height_ratios=[1, .1, .1], hspace=.03)
    a = fig.add_subplot(g[0]); E = lambda n: -13.6/n**2
    # trục năng lượng thật ở phần dưới, giữ đúng tỉ lệ
    a.set(xlim=(0, 10), ylim=(-14.6, 1.6)); a.spines["bottom"].set_visible(False); a.set_xticks([])
    a.set_yticks([-13.6, -10, -5, -3.4, 0]); a.set_yticklabels(["−13,6", "−10", "−5", "−3,4", "0"]); a.set_ylabel("năng lượng (eV)")
    for n in range(1, 9): a.plot([.2, 8.6], [E(n)]*2, color="k", lw=.9 if n < 4 else .5)
    a.axhspan(0, .55, xmin=.02, xmax=.86, color=XANHN, lw=0); a.text(8.75, .5, "tự do", va="center", fontsize=7.5)
    for n, s in ((1, "$n=1$"), (2, "$n=2$"), (3, "$n=3$")): a.text(8.75, E(n)-(.65 if n == 3 else 0), s, va="center", fontsize=7.5)
    a.text(8.75, -.85, "$n=4,5,…$", va="center", fontsize=7.5)
    day = [("Lyman", 1, .5, XANH, "tử ngoại"), ("Balmer", 2, 3.1, DO, "khả kiến"), ("Paschen", 3, 5.6, LUC, "hồng ngoại")]
    for ten, l, x0, m, vung in day:
        for i, n in enumerate(range(l+1, l+6)):
            a.annotate("", (x0+.32*i, E(l)), (x0+.32*i, E(n)), arrowprops=dict(arrowstyle="-|>", color=m, lw=1, mutation_scale=6, shrinkA=0, shrinkB=0))
        if l == 1: a.text(x0+1.75, -8.3, ten+"\n"+vung, color=m, fontsize=8, va="center")
        if l == 2: a.text(x0+.6, E(2)-.35, ten+"\n"+vung, color=m, fontsize=8, ha="center", va="top")
        if l == 3: a.text(x0+.6, -4.0, ten+"\n"+vung, color=m, fontsize=8, ha="center", va="top"); a.plot([x0+.6]*2, [-1.75, -3.9], color=m, lw=.5, ls=":")
    lam = [1e9/(RH*(1/4-1/n**2)) for n in range(3, 10)]; L = np.linspace(380, 750, 1200)
    nen = np.array([mau_song(l) for l in L])[None]
    for k, ten in ((1, "hấp thụ"), (2, "phát xạ")):
        b = fig.add_subplot(g[k]); b.set(xlim=(380, 750), ylim=(0, 1), yticks=[]); [s.set_visible(False) for s in b.spines.values()]
        b.set_ylabel(ten, rotation=0, ha="right", va="center")
        if k == 1: b.imshow(nen, extent=(380, 750, 0, 1), aspect="auto"); b.set_xticks([])
        else: b.set_facecolor("k"); b.set_xticks([410.3, 434.2, 486.3, 656.5]); b.set_xticklabels(["410", "434", "486", "656"]); b.get_xticklabels()[0].set_ha("right"); b.set_xlabel("bước sóng (nm)")
        for l in lam:
            if l > 382: b.axvline(l, color="k" if k == 1 else mau_song(l), lw=1.3)
    luu(fig, "ch1/figELevelInHydro.pdf")

def xoan_oc():
    re = e**2/(4*np.pi*e0*me*c**2); tau = a0**3/(4*re**2*c)
    f = lambda r: np.sqrt(e**2/(4*np.pi*e0*me*r**3))/2/np.pi
    fig, (a, b) = plt.subplots(1, 2, figsize=(NHO*RONG+.1, 1.6)); t = 1-np.linspace(0, 1, 2000)**3
    r = (1-t)**(1/3); a.plot(t*tau*1e12, r, color=XANH); a.set(xlim=(0, 17), ylim=(0, 1.08), xlabel="thời gian (ps)", ylabel="$r/a_0$"); phay(a, "y")
    a.plot([tau*1e12], [0], "o", color=DO, ms=5, clip_on=False, zorder=5); a.annotate(r"$\tau=15{,}6$ ps", (tau*1e12, .02), (4.2, .14), color=DO, fontsize=8, arrowprops=dict(arrowstyle="-", color=DO, lw=.6))
    m = r > .02; lam = c/f(r[m]*a0)*1e9
    b.semilogy(t[m]*tau*1e12, lam, color=XANH); b.set(xlim=(0, 17), ylim=(.1, 1500), xlabel="thời gian (ps)", ylabel="bước sóng phát ra (nm)")
    b.set_yticks([.1, 1, 10, 100, 1000]); b.set_yticklabels(["0,1", "1", "10", "100", "1000"])
    for l in (656.5, 486.3, 434.2, 410.3, 121.6, 102.6): b.axhline(l, color=DO, lw=.6)
    b.text(16.8, 215, "vạch đo được", color=DO, ha="right", va="center", fontsize=7.5); b.text(.6, 4, "tính theo\nvật lí cổ điển", color=XANH, fontsize=7.5, va="center"); a.set_xticks([0, 5, 10, 15]); b.set_xticks([0, 5, 10, 15])
    for ax, s in ((a, "(a)"), (b, "(b)")): ax.set_title(s, loc="left")
    luu(fig, "ch1/figXoanOc.pdf")

def thoi_gian_song():
    """Mạch câu hỏi của cuốn sách: một vật tồn tại được bao lâu, trên thang log (giây)."""
    nam = 3.156e7
    ds = [("nguyên tử hydrogen cổ điển", 1.56e-11, "2", 1), ("hydrogen ở trạng thái 2p", 1.6e-9, "8", 0), ("poloni-212".replace("poloni", "polonium"), 3e-7, "4, 8", 0),
          ("qubit siêu dẫn", 1e-4, "12", 0), ("trạng thái trên của vạch 21 cm", 1.1e7*nam, "8", 0), ("Mặt Trời chỉ nhờ hấp dẫn", 3.1e7*nam, "1", 1),
          ("uranium-238", 4.47e9*nam, "4, 8", 0), ("Mặt Trời nhờ phản ứng hạt nhân", 1e10*nam, "4", 0)]
    fig, a = plt.subplots(figsize=(4.35, 2.3)); n = len(ds)
    for i, (ten, t, ch, sai) in enumerate(ds):
        y = n-1-i; m = DO if sai else XANH
        a.plot([1e-13, t], [y, y], color="#DDDDDD", lw=.7, zorder=0); a.plot(t, y, "o", ms=6, color=m, mfc="white" if sai else m, mew=1.4)
        a.text(3e-14, y, ten, ha="right", va="center", fontsize=8); a.text(3e20, y, ch, ha="center", va="center", fontsize=8)
    a.text(3e20, n-.25, "chương", ha="center", va="bottom", fontsize=7.5, color=XAM)
    a.set_xscale("log"); a.set(xlim=(1e-13, 1e19), ylim=(-.6, n-.4)); a.set_yticks([]); a.spines["left"].set_visible(False)
    T = [1e-12, 1e-6, 1, nam*1e0, nam*1e6, nam*1e9]
    a.set_xticks(T); a.set_xticklabels(["1 ps", "1 µs", "1 s", "1\nnăm", "triệu\nnăm", "tỉ\nnăm"], fontsize=7.2); a.minorticks_off()
    a.legend(handles=[Line2D([], [], marker="o", ls="", color=DO, mfc="white", mew=1.4, label="theo vật lí cổ điển"), Line2D([], [], marker="o", ls="", color=XANH, label="đo được hoặc tính theo cơ học lượng tử")], loc="upper center", bbox_to_anchor=(.32, -.24), ncol=2, columnspacing=1.2, handletextpad=.2)
    luu(fig, "ch1/figThoiGianSong.pdf")

def tuong_ung():
    fig, a = plt.subplots(figsize=(2.6, 1.7)); n = np.unique(np.round(np.logspace(np.log10(2), 3, 60)))
    q = (1/(n-1)**2-1/n**2)/(2/n**3); a.semilogx(n, q, "o", color=XANH, ms=3.2); a.axhline(1, color=DO, lw=1, ls="--")
    a.set(xlim=(1.7, 1200), ylim=(.8, 3.2), xlabel="số lượng tử $n$", ylabel=r"$\nu_{n\to n-1}/f_n$"); a.set_xticks([2, 5, 10, 100, 1000]); a.set_xticklabels(["2", "5", "10", "100", "1000"]); a.minorticks_off(); phay(a, "y")
    a.text(1100, 1.06, "vật lí cổ điển", color=DO, ha="right", va="bottom", fontsize=7.5)
    a.annotate("H109α", (110, 1.0138), (110, 1.75), ha="center", fontsize=7.5, arrowprops=dict(arrowstyle="-|>", lw=.7, color="k", mutation_scale=6))
    luu(fig, "ch1/figTuongUng.pdf")

def tan_xa():
    """Hạt alpha 7,7 MeV tới nguyên tử vàng. (a) Thomson, độ lệch vẽ phóng đại. (b) hạt nhân điểm, đơn vị d = 29,6 fm."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(NHO*RONG, 1.5), gridspec_kw=dict(width_ratios=[1, 1.1]))
    a.add_patch(plt.Circle((0, 0), 1, fc=DON, ec=DO, lw=.8)); th = np.linspace(0, 2*np.pi, 200)
    for y in np.linspace(-.75, .75, 6):
        a.annotate("", (1.75, y*1.03), (-1.7, y), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=1, mutation_scale=7, shrinkA=0, shrinkB=0))
    a.set(xlim=(-1.8, 1.9), ylim=(-1.25, 1.25)); a.set_aspect("equal"); a.axis("off"); a.text(0, -1.28, "bán kính cỡ $10^{-10}$ m", ha="center", va="top", fontsize=7.5)
    from scipy.integrate import solve_ivp
    for p in (-1.2, -.5, -.12, .12, .5, 1.2):     # tham số va chạm theo đơn vị d = 2Ze²/(4πε0 E)
        F = lambda t, z: [z[2], z[3], .5*z[0]/np.hypot(z[0], z[1])**3, .5*z[1]/np.hypot(z[0], z[1])**3]
        s = solve_ivp(F, (0, 40), [-14, p, np.sqrt(1-1/14), 0], rtol=1e-9, atol=1e-10, max_step=.05); x, y = s.y[:2]
        k = (abs(x) < 3.3) & (abs(y) < 3.2); x, y = x[k], y[k]; b.plot(x, y, color=XANH, lw=1)
        b.annotate("", (x[-1], y[-1]), (x[-6], y[-6]), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=1, mutation_scale=7, shrinkA=0, shrinkB=0))
    b.plot(0, 0, "o", color=DO, ms=5); b.plot([1.9, 2.9], [-2.95]*2, color="k", lw=1.2); b.text(2.4, -2.85, "30 fm", ha="center", va="bottom", fontsize=7.5)
    b.set(xlim=(-3.4, 3.4), ylim=(-3.3, 3.3)); b.set_aspect("equal"); b.axis("off")
    for ax, s in ((a, "(a)"), (b, "(b)")): ax.text(0, 1.0, s, transform=ax.transAxes, va="top")
    luu(fig, "ch1/figTanXaAlpha.pdf")

if __name__ == "__main__":
    muc_nang_luong(); xoan_oc(); thoi_gian_song(); tuong_ung(); tan_xa()
