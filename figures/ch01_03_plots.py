from figure_style import *
from scipy.constants import h, c, k, hbar, m_e, e

def vat_den():
    B = lambda l, T: 2*np.pi*h*c**2/l**5/np.expm1(h*c/(l*k*T))
    l = np.linspace(0.25, 6, 700)*1e-6
    fig, ax = plt.subplots(figsize=(2.75, 1.85))
    Ts = [2000, 1800, 1600, 1400]; mau = ["#00304F", "#1F6C9E", "#6FA6C7", "#A9C9DD"]
    for T, m in zip(Ts, mau):
        ax.plot(l*1e6, B(l, T)/1e11, color=m)
        lm = 2.897772e-3/T; ax.plot(lm*1e6, B(lm, T)/1e11, "o", ms=3.2, color=DO, zorder=5)
    for T, m, x in zip(Ts, mau, (2.12, 2.12, 2.12, 2.12)):
        pass
    T = np.linspace(1250, 2090, 200); lm = 2.897772e-3/T
    ax.plot(lm*1e6, B(lm, T)/1e11, ":", color=DO, lw=1.1)
    ax.text(1.62, 4.35, r"$\lambda_\mathrm{m}T=\mathrm{const}$", color=DO, ha="left", fontsize=7.5)
    rj = 2*np.pi*c*k*2000/l**4/1e11
    ax.plot(l*1e6, rj, "--", color=NAU)
    ax.text(3.75, 4.15, "Rayleigh–Jeans\n(2000 K)", color=NAU, fontsize=7.5, va="center")
    ax.legend(handles=[plt.Line2D([], [], color=m, label=f"{T} K") for T, m in zip(Ts, mau)], loc="center right", bbox_to_anchor=(1.03, .56), labelspacing=.25)
    ax.set(xlim=(0, 6), ylim=(0, 4.8), xlabel=r"Bước sóng $\lambda$ (μm)", ylabel=r"$I(\lambda)$ ($10^{11}$ W/m$^3$)")
    luu(fig, "ch1/figBlackBody.pdf")

def song_dung_nguyen_tu():
    """Theo bố cục của hình trong bản 2022: n = 1 đến 5 và 5,3; ghi một bước sóng, đánh dấu chỗ không khép kín."""
    fig, axs = plt.subplots(2, 3, figsize=(NHO*RONG+.1, 2.3)); A = .2
    for a, n in zip(axs.flat, (1, 2, 3, 4, 5, 5.3)):
        a.set_aspect("equal"); a.axis("off"); ho = n != int(n); f = np.linspace(0, 2*np.pi, 500); g = np.linspace(0, 2*np.pi, 1500)
        a.plot(np.cos(f), np.sin(f), color="k", lw=.6, ls=":")
        for d, ls, lw in ((1, "-", 1.2), (-1, (0, (3, 1.6)), .8))[:1 if ho else 2]:
            r = 1+d*A*np.sin(n*g+(np.pi/2 if n == 1 else 0)-(.94 if ho else 0)); a.plot(r*np.cos(g), r*np.sin(g), color=DO, lw=lw, ls=ls)
            if ho and d == 1: a.plot([r[0], r[-1]], [0, 0], "o-", color=XANH, ms=3, lw=1, zorder=6)
        if ho:
            a.text(0, 0, "$n=5{,}3$", ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="none", pad=1.2), zorder=5)
            a.annotate("không\nkhép kín", (1.2, 0), (1.42, 0), fontsize=7.5, color=XANH, va="center", ha="left")
        else:
            a.text(0, 0, f"$n={n}$", ha="center", va="center", fontsize=8); t = np.linspace(-np.pi/n, np.pi/n, 200)*(.985 if n == 1 else 1); q = 1.36
            a.plot(q*np.cos(t), q*np.sin(t), color=XANH, lw=.9)
            for u in (0, -1): a.plot([(q-.09)*np.cos(t[u]), (q+.09)*np.cos(t[u])], [(q-.09)*np.sin(t[u]), (q+.09)*np.sin(t[u])], color=XANH, lw=.9)
            a.text(q+.1, 0, r"$\lambda$", color=XANH, va="center", fontsize=8.5)
        a.set_xlim(-1.45, 1.75 if not ho else 1.75); a.set_ylim(-1.47, 1.47)
    luu(fig, "ch1/figStandingWaveInAtom.pdf")

def cosxt():
    fig, (a, b) = plt.subplots(1, 2, figsize=(3.75, 1.6)); x = np.linspace(-.3, 11, 600)
    for d, al in ((.45, .65), (.9, .45), (1.35, .28)): a.plot(x, np.cos(x-d), color="k", alpha=al, lw=1, ls="--")
    a.plot(x, np.cos(x), color=DO)
    a.annotate("", (1.35, 1.22), (0, 1.22), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=1, shrinkA=0, shrinkB=0)); a.text(1.6, 1.2, "$vt$", color=XANH, va="center")
    a.plot([], [], color=DO, label="$t=0$"); a.plot([], [], "--k", lw=1, label=r"$t\neq0$"); a.legend(loc="upper right", ncol=2, bbox_to_anchor=(1.02, 1.17))
    ks = [(1, .55, 0), (1.35, .5, .5), (1.8, .45, 1.1)]; t = 0
    for q, A, p in ks: y = A*np.cos(q*x-p); t = t+y; b.plot(x, y, color=XANH, lw=.9, alpha=.75)
    b.plot(x, t, color=DO)
    for ax, s in ((a, "(a)"), (b, "(b)")):
        ax.spines["bottom"].set_position(("data", 0)); ax.spines["left"].set_position(("data", 0)); ax.set(xlim=(-.4, 12.4), ylim=(-1.6, 1.6)); truc(ax)
        ax.text(12.3, .1, "$x$", va="bottom", ha="right"); ax.text(-.25, 1.6, r"$\psi$", ha="right", va="top"); ax.set_title(s, y=-.12, va="top")
    luu(fig, "ch1/figCosxt.pdf")

def bo_song_4():
    x = np.linspace(-110, 110, 22000); C = lambda q: sum(np.cos(i*x) for i in q)
    f1 = C([5, 5.25]); f2 = C([4.75, 4.875, 5, 5.125, 5.25])
    f3 = C(4.8125+.0625*np.arange(7)); f = [f1, f2, f3, f1+f2+f3]
    env = [2*abs(np.cos(.125*x)), abs(np.sin(5*.0625*x)/np.sin(.0625*x+1e-12)), abs(np.sin(7*.03125*x)/np.sin(.03125*x+1e-12))]
    fig, axs = plt.subplots(2, 2, figsize=(NHO*RONG, 1.85), sharex=True)
    for i, (a, y) in enumerate(zip(axs.flat, f)):
        a.plot(x, y, color=DO if i == 3 else XANH, lw=.22, rasterized=False)
        if i < 3: a.plot(x, env[i], color="k", lw=.6); a.plot(x, -env[i], color="k", lw=.6)
        M = abs(y).max()*1.15; a.set(ylim=(-M, M), xlim=(-110, 110)); a.set_title(["(a) $f_1$", "(b) $f_2$", "(c) $f_3$", "(d) $f_4=f_1+f_2+f_3$"][i], loc="left")
        a.set_xticks([-100, -50, 0, 50, 100])
        if i > 1: a.set_xlabel("$x$")
    luu(fig, "ch1/figWavePack.pdf")

def bo_song_gauss():
    fig, axs = plt.subplots(2, 2, figsize=(NHO*RONG, 1.95)); K = np.linspace(0, 10, 500); x = np.linspace(-6, 6, 1500)
    for r, s in enumerate((.45, 1.1)):
        a, b = axs[r]; A = np.exp(-(K-5)**2/2/(2*s*s)*2); a.fill_between(K, A, color=XANHN, alpha=.6, lw=0); a.plot(K, A, color=XANH)
        # |A|^2 có độ lệch chuẩn s/sqrt2*..., psi là biến đổi Fourier của A
        G = np.exp(-(x*s)**2/2); b.plot(x, G*np.cos(5*x), color=XANH, lw=1); b.plot(x, G, "--", color=DO, lw=.9); b.plot(x, -G, "--", color=DO, lw=.9)
        h1 = np.exp(-.25); D = s/np.sqrt(2); X = 1/s/np.sqrt(2); a.annotate("", (5, h1), (5+D, h1), arrowprops=dict(arrowstyle="<|-|>", lw=.9, shrinkA=0, shrinkB=0, mutation_scale=7)); a.text(5+D+.25, h1+.03, r"$\Delta k$")
        a.plot([5, 5], [0, 1], ":", color=XAM, lw=.8); b.plot([0, 0], [0, 1], ":", color=XAM, lw=.8)
        b.annotate("", (0, 1.16), (X, 1.16), arrowprops=dict(arrowstyle="<|-|>", lw=.9, shrinkA=0, shrinkB=0, mutation_scale=7)); b.text(X+.25, 1.12, r"$\Delta x$"); b.plot([X]*2, [h1, 1.16], ":", color=XAM, lw=.8)
        a.set(xlim=(0, 10.3), ylim=(0, 1.3)); b.set(xlim=(-6, 6.3), ylim=(-1.15, 1.45)); b.spines["bottom"].set_position(("data", 0)); truc(a); truc(b)
        a.text(5, -.06, "$k_0$", ha="center", va="top"); a.text(10.3, -.06, "$k$", va="top", ha="right"); a.text(.25, 1.3, "$A(k)$", va="top"); b.text(6.3, -.1, "$x$", va="top", ha="right"); b.text(-5.8, 1.45, r"$\psi(x)$", va="top")
    luu(fig, "ch1/figWavePackage.pdf")

def young():
    fig = plt.figure(figsize=(3.35, 1.72)); a = fig.add_axes([0, 0, .8, 1]); a.set(xlim=(-2.3, 6.9), ylim=(-2.6, 3.1)); a.axis("off"); a.set_aspect("equal", adjustable="box")
    lam, d = .36, 1.5; X, Y = np.meshgrid(np.linspace(0, 5, 900), np.linspace(-2.4, 2.4, 860)); r1 = np.hypot(X, Y-d/2); r2 = np.hypot(X, Y+d/2)
    q = 2*np.pi/lam; W = np.cos(q*r1)/np.sqrt(r1+.35)+np.cos(q*r2)/np.sqrt(r2+.35)
    a.imshow(W, extent=(0, 5, -2.4, 2.4), origin="lower", cmap=HAIDAU, vmin=-2.1, vmax=2.1, alpha=.85, interpolation="bilinear")
    for x in np.arange(-2.05, -.05, lam): a.plot([x, x], [-2.1, 2.1], color=XANH, lw=1.1)
    for y0, y1 in ((-2.4, -d/2-.09), (-d/2+.09, d/2-.09), (d/2+.09, 2.4)): a.fill_between([-.07, .07], y0, y1, color="k", lw=0)
    a.fill_between([5, 5.08], -2.4, 2.4, color="k", lw=0)
    y = np.linspace(-2.4, 2.4, 1200); R1 = np.hypot(5, y-d/2); R2 = np.hypot(5, y+d/2); I = np.cos(q*(R1-R2)/2)**2
    a.plot(5.15+1.1*I, y, color=DO, lw=1.2)
    a.annotate("", (-.42, d/2), (-.42, -d/2), arrowprops=dict(arrowstyle="<|-|>", lw=.8, shrinkA=0, shrinkB=0, mutation_scale=7)); a.text(-.5, 0, "$a$", ha="right", va="center", bbox=dict(fc="w", ec="none", pad=.8))
    a.text(.16, d/2+.13, "S$_1$", bbox=dict(fc="w", ec="none", pad=.6, alpha=.85), fontsize=7.5); a.text(.16, -d/2-.36, "S$_2$", bbox=dict(fc="w", ec="none", pad=.6, alpha=.85), fontsize=7.5)
    fig.canvas.draw(); q0 = fig.transFigure.inverted().transform(a.transData.transform([(5, -2.4), (5, 2.4)])); b = fig.add_axes([.83, q0[0][1], .15, q0[1][1]-q0[0][1]]); b.imshow(np.tile(I[:, None], (1, 60)), cmap="Greys_r", aspect="auto", origin="lower"); b.set_xticks([]); b.set_yticks([])
    a.text(5.04, 2.55, "màn", ha="right", va="bottom", fontsize=7.5); a.text(5.2, 2.55, "cường độ", color=DO, ha="left", va="bottom", fontsize=7.5); b.set_title("ảnh trên màn", fontsize=7.5, pad=3)
    luu(fig, "ch1/figYoungDif.pdf")

def heisenberg():
    fig, a = plt.subplots(figsize=(3.1, 1.75)); x = np.linspace(.16, 4, 400); y = .5/x
    a.fill_between(x, y, 3.2, color=XANHN, alpha=.75, lw=0); a.fill_between([4, 4.001], 0, 0); a.plot(x, y, color=XANH, lw=1.8)
    a.set(xlim=(0, 4), ylim=(0, 3.2)); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(r"$\Delta x$", loc="right"); a.set_ylabel(r"$\Delta p_x$", loc="top", rotation=0, labelpad=2)
    a.text(2.35, 1.9, "Trạng thái được phép\n"+r"$\Delta x\,\Delta p_x\geq\hbar/2$", ha="center", color=XANH)
    a.annotate("Không có trạng thái nào\n"+r"$\Delta x\,\Delta p_x<\hbar/2$", (.5, .45), (-.25, .5), ha="right", va="center", color=DO, fontsize=7.5, annotation_clip=False, arrowprops=dict(arrowstyle="-|>", color=DO, lw=.7, mutation_scale=7))
    luu(fig, "ch1/figHeisenberg.pdf")

def lan_toa():
    """Bó sóng Gauss tự do: (a) lan toả, (b) thời gian để độ rộng tăng gấp đôi."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(NHO*RONG+.2, 1.55), width_ratios=(1.15, 1)); x = np.linspace(-4, 26, 1500)
    for T, m, ls in ((0, XANH, "-"), (2, DO, "--"), (4, NAU, "-.")):
        s = np.sqrt(1+(T/2)**2*3/3); y = np.exp(-(x-5*T)**2/2/s**2)/s; a.plot(x, y, ls, color=m); a.text(5*T, 1/s+.04, ["$t=0$", "$t=t_1$", "$t=2t_1$"][T//2], ha="center", color=m)
    a.set(xlim=(-4, 28), ylim=(0, 1.2), ylabel=r"$|\psi|^2$"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("$x$", loc="right"); chu(a, "(a)", .08)
    hb = 1.0546e-34; D = np.logspace(-10.3, -3, 50)
    for m, ten, c, ls in ((9.109e-31, "điện tử", XANH, "-"), (1.197e-24, "C$_{60}$", DO, "--"), (1e-15, "hạt bụi 1 pg", NAU, "-.")):
        t = 2*np.sqrt(3)*m*D**2/hb; b.loglog(D, t, ls, color=c); 
    b.text(1.2e-6, 1e-15, "điện tử", color=XANH); b.text(7e-11, 3e-6, "C$_{60}$", color=DO); b.text(7e-11, 1.5e9, "hạt bụi 1 pg", color=NAU, fontsize=7.5)
    b.axhline(3.156e7*4.5e9, color=XAM, lw=.7, ls=":"); b.text(9e-4, 1.2e18, "tuổi Trái Đất", ha="right", fontsize=7.5, color=XAM)
    b.set(xlim=(5e-11, 1e-3), ylim=(1e-17, 1e22), xlabel=r"$\Delta x_0$ (m)", ylabel="thời gian (s)"); b.set_yticks([1e-15, 1e-5, 1e5, 1e15]); b.set_xticks([1e-10, 1e-8, 1e-6, 1e-4]); b.minorticks_off(); chu(b, "(b)", .08)
    luu(fig, "ch1/figLanToa.pdf")

def khoi_luong():
    """Khối lượng của các vật đã quan sát được giao thoa hoặc nhiễu xạ."""
    N = [(1927, 5.486e-4, "điện tử", (4, -1), "left"), (1930, 4.0026, "He, H$_2$", (4, 5), "left"), (1969, 1.0087, "neutron", (0, -11), "center"), (1988, 22.99, "nguyên tử Na", (-5, 3), "right"), (1999, 720.7, "C$_{60}$", (-5, 2), "right"),
         (2003, 1632, "", (0, 0), "right"), (2011, 6910, "", (0, 0), "right"), (2013, 10123, "phân tử hữu cơ", (-7, 0), "right"), (2019, 25000, "", (0, 0), "left"), (2026, 172000, "hạt nano Na", (-5, 2), "right")]
    fig, a = plt.subplots(figsize=(RONG*.62, 1.75)); a.semilogy([n[0] for n in N], [n[1] for n in N], "o", ms=4.5, color=XANH)
    for x, y, t, d, h in N:
        if t: a.annotate(t, (x, y), d, textcoords="offset points", ha=h, va="center" if d[1] < 5 and d[1] > -5 else "baseline", fontsize=7.5)
    a.set(xlim=(1920, 2030), ylim=(1e-4, 2e6), xlabel="năm", ylabel="khối lượng (u)"); a.set_yticks([1e-4, 1e-2, 1, 1e2, 1e4, 1e6]); a.minorticks_off(); luu(fig, "ch1/figKhoiLuongGiaoThoa.pdf")

def nang_luong_bat_dinh():
    """Năng lượng của điện tử trong nguyên tử hydrogen ước lượng bằng hệ thức bất định."""
    r = np.linspace(.18, 5, 800); K = 13.606/r**2; V = -27.211/r; fig, a = plt.subplots(figsize=(RONG*.52, 1.75)); a.axhline(0, color="k", lw=.5)
    a.plot(r, K, "--", color=DO); a.plot(r, V, "-.", color=LUC); a.plot(r, K+V, color=XANH, lw=1.9); a.plot(1, -13.606, "o", ms=4.5, color=XANH); a.plot([1, 1], [-45, -13.6], ":", color=XAM, lw=.8); a.plot([0, 1], [-13.606]*2, ":", color=XAM, lw=.8)
    a.text(1.0, 26, r"$\hbar^2/2m_\mathrm{e}r^2$", color=DO); a.text(1.45, -31, r"$-\mathrm{e}^2/4\pi\epsilon_0 r$", color=LUC); a.text(1.62, -4.8, "$E(r)$", color=XANH, va="center", ha="center")
    a.set(xlim=(0, 5), ylim=(-45, 45), xlabel="$r/a_0$", ylabel="năng lượng (eV)"); a.set_yticks([-40, -13.6, 0, 20, 40]); a.set_yticklabels(["−40", "−13,6", "0", "20", "40"]); luu(fig, "ch1/figNangLuongBatDinh.pdf")

def millikan():
    """Millikan 1916, sodium. Hoành độ là tần số các vạch thuỷ ngân 5461, 4339, 4047, 3650, 3126 và 2535 Å.
    Tung độ của năm điểm đầu lấy theo đường thẳng hình 6 của bài báo (độ dốc 4,124e-15 V.s, cắt trục ở 43,9e13 Hz, sai lệch
    dưới 0,01 V theo bài báo); điểm thứ sáu là 0,52 V + 2,51 V hiệu điện thế tiếp xúc = 3,03 V."""
    x = np.array([54.9, 69.1, 74.1, 82.1, 95.9, 118.3]); K = np.array([.45, 1.04, 1.24, 1.58, 2.14, 3.03])
    fig, a = plt.subplots(figsize=(NHO*RONG, 1.95)); t = np.array([43.9, 122]); a.plot(t, .4124*(t-43.9)/10, color=XANH, lw=1.1)
    a.plot([36, 43.9], [.4124*(36-43.9)/10, 0], "--", color=XANH, lw=.8); a.plot(x, K, "o", ms=4.5, color=DO, zorder=5); a.axhline(0, color="k", lw=.5)
    a.annotate(r"$\nu_0$", (43.9, 0), (47.5, .62), ha="center", fontsize=8.5, arrowprops=dict(arrowstyle="-|>", lw=.7, color="k", mutation_scale=6))
    a.set(xlim=(35, 125), ylim=(-.4, 3.6), xlabel=r"Tần số $\nu$ ($10^{13}$ Hz)", ylabel="Động năng cực đại (eV)"); a.set_xticks(range(40, 121, 20)); a.set_yticks([0, 1, 2, 3]); a.text(102, 1.62, "natri", color=XANH, fontsize=8)
    luu(fig, "ch1/fig1Photoelec2.pdf")

# Số liệu số hoá từ hình của bản thảo trước (Ulrey 1918), cặp (bước sóng tính bằng angstrom, cường độ)
XR = {
    "W": [(0.355,0.63),(0.372,3.04),(0.39,5.08),(0.405,6.11),(0.425,7.18),(0.442,8.0),(0.457,8.47),(0.477,8.93),(0.494,9.03),(0.511,9.04),(0.529,9.04),(0.546,8.68),(0.564,8.49),(0.584,7.55),(0.601,7.23),(0.618,6.69),(0.635,6.1),(0.652,5.59),(0.723,3.74),(0.755,3.17),(0.791,2.64),(0.827,2.14),(0.863,1.78),(0.897,1.6)],
    "Mo": [(0.358,0.43),(0.374,1.78),(0.393,2.76),(0.408,3.72),(0.426,4.08),(0.445,4.54),(0.462,4.79),(0.481,4.85),(0.496,5.05),(0.515,5.07),(0.531,4.98),(0.548,4.84),(0.565,4.79),(0.587,4.43),(0.602,4.44),(0.611,7.29),(0.638,8.06),(0.644,4.56),(0.652,3.92),(0.663,3.69),(0.673,3.63),(0.681,3.94),(0.687,4.74),(0.688,8.01),(0.713,9.08),(0.723,2.95),(0.732,2.64),(0.742,2.58),(0.758,2.2),(0.774,1.99),(0.795,1.84),(0.81,1.58),(0.829,1.43),(0.865,1.2),(0.9,1.06)],
    "Cr": [(0.372,0.4),(0.389,0.96),(0.405,1.56),(0.423,1.86),(0.442,2.43),(0.457,2.84),(0.477,3.04),(0.493,3.13),(0.511,3.31),(0.527,3.38),(0.545,3.4),(0.562,3.38),(0.582,3.2),(0.599,3.04),(0.616,2.89),(0.632,2.84),(0.649,2.77),(0.67,2.63),(0.755,1.42),(0.862,0.81),(0.93,0.6)],
    "50": [(0.275,2.44),(0.309,6.61),(0.343,9.04),(0.38,11.38),(0.412,12.43),(0.448,12.89),(0.483,12.93),(0.519,12.55),(0.551,11.81),(0.587,10.69),(0.622,9.2),(0.658,8.4),(0.693,7.23),(0.729,6.18),(0.763,5.33),(0.797,4.3),(0.832,3.49),(0.869,3.04),(0.903,2.6),(0.938,2.26),(0.975,2.14)],
    "40": [(0.345,3.1),(0.382,5.6),(0.416,7.55),(0.447,8.37),(0.483,8.74),(0.517,8.81),(0.554,8.12),(0.586,7.53),(0.623,6.66),(0.661,5.99),(0.694,5.08),(0.728,4.46),(0.766,3.7),(0.798,3.04),(0.832,2.39),(0.869,2.05),(0.902,1.75),(0.939,1.55),(0.973,1.41)],
    "35": [(0.38,1.94),(0.413,4.43),(0.448,5.72),(0.482,6.31),(0.52,6.56),(0.554,6.4),(0.59,5.83),(0.624,5.21),(0.66,4.39),(0.766,2.69),(0.868,1.63),(0.976,1.12)],
    "30": [(0.45,1.82),(0.484,3.15),(0.517,3.86),(0.556,4.09),(0.588,4.02),(0.624,3.65),(0.66,3.36),(0.693,2.83),(0.728,2.37),(0.764,1.96),(0.801,1.57),(0.831,1.29),(0.869,1.09),(0.902,0.91),(0.939,0.88),(0.975,0.88)],
    "25": [(0.519,0.72),(0.555,1.57),(0.59,2.05),(0.623,2.14),(0.658,2.05),(0.692,1.82),(0.728,1.64),(0.767,1.39),(0.801,1.09),(0.833,0.93),(0.869,0.7),(0.902,0.62),(0.938,0.52),(0.976,0.42)],
    "20": [(0.623,0.08),(0.659,0.4),(0.692,0.58),(0.728,0.63),(0.763,0.58),(0.797,0.49),(0.833,0.45),(0.869,0.36),(0.901,0.31),(0.938,0.25),(0.976,0.08)],
}

def tia_x():
    """(a) W, Mo, Cr ở 35 kV; (b) W ở sáu điện thế. Đường cong nội suy trơn qua các điểm và điểm cắt trục hoành."""
    from scipy.interpolate import PchipInterpolator
    fig, (a, b) = plt.subplots(1, 2, figsize=(RONG*.98, 1.95))
    def ve(ax, D, l0, m, mk, them=()):
        D = np.array(D); Q = np.array(sorted([(l0, 0), *map(tuple, D), *them])); x = np.linspace(l0, Q[-1, 0], 900)
        ax.plot(x, PchipInterpolator(*Q.T)(x), color=m, lw=.9); ax.plot(*D.T, mk, ms=2.6, color=m, mew=0)
    ve(a, XR["W"], .353, XANH, "D"); ve(a, XR["Mo"], .353, DO, "o", ((.615, 12), (.634, 12), (.6905, 12), (.7115, 12))); ve(a, XR["Cr"], .353, LUC, "s")
    a.text(.47, 9.2, "W", color=XANH, ha="center", va="bottom"); a.text(.505, 5.25, "Mo", color=DO, ha="center", va="bottom"); a.text(.505, 2.55, "Cr", color=LUC, ha="center", va="top")
    a.text(.6, 9.9, r"K$\beta$", color=DO, ha="right", va="top", fontsize=8); a.text(.728, 9.9, r"K$\alpha$", color=DO, ha="left", va="top", fontsize=8)
    for k, l0, m, mk, x, y in (("50", .25, XANH, "o", .37, 12.3), ("40", .31, DO, "^", .425, 8.6), ("35", .353, "#A03A78", "v", .455, 6.35), ("30", .41, "#3F8FBF", "s", .478, 3.9), ("25", .49, LUC, "D", .545, 1.95), ("20", .62, "k", "o", .628, .78)):
        ve(b, XR[k], l0, m, mk); b.text(x, y, k+(" kV" if k == "50" else ""), color=m, ha="right", va="center", fontsize=7.5)
    for ax, s, X, M in ((a, "(a)", (.2, 1), 10), (b, "(b)", (.1, 1), 14)):
        ax.set(xlim=X, ylim=(0, M), xlabel="Bước sóng (Å)"); phay(ax, "x"); ax.set_xticks([.2, .4, .6, .8, 1.]); ax.set_title(s, loc="left")
    a.set_yticks([0, 2, 4, 6, 8, 10]); b.set_yticks([0, 4, 8, 12]); a.set_ylabel("Cường độ (đơn vị tuỳ ý)")
    a.annotate(r"$\lambda_\mathrm{min}$", (.353, 0), (.285, 2.4), ha="center", fontsize=8, arrowprops=dict(arrowstyle="-|>", lw=.7, color="k", mutation_scale=6, shrinkB=1))
    b.annotate(r"$\lambda_\mathrm{min}$", (.25, 0), (.19, 3.4), ha="center", fontsize=8, arrowprops=dict(arrowstyle="-|>", lw=.7, color="k", mutation_scale=6, shrinkB=1))
    luu(fig, "ch1/figXrayEm.pdf")

def compton():
    """Số hoá từ hình của bản thảo trước (Compton 1923). Hoành độ là góc lệch tính bằng phút, kể từ 6 độ 30 phút."""
    from scipy.interpolate import PchipInterpolator
    g = lambda P, y0, H: np.array([((x-150)/9.4, (y0-y)/H) for x, y in P])
    A = g([(201, 358), (229, 316), (256, 145), (286, 103), (310, 280), (343, 366), (375, 374), (402, 381)], 381, 305)
    B = g([(161, 763), (190, 801), (216, 747), (243, 720), (270, 669), (302, 723), (328, 776), (359, 779), (388, 691), (415, 662), (444, 593), (473, 531), (499, 532), (525, 604), (553, 693), (585, 757), (622, 790)], 805, 305)
    La = g([(150, 381), (200, 361), (229, 316), (256, 145), (264, 95), (273, 82), (283, 95), (310, 280), (343, 362), (375, 377), (400, 381)], 381, 305)
    Lb = g([(160, 778), (178, 787), (195, 785), (216, 747), (243, 700), (262, 672), (271, 669), (283, 674), (302, 723), (325, 776), (342, 782), (359, 775), (388, 716), (415, 655), (444, 590), (473, 525), (487, 510), (499, 522), (525, 610), (553, 698), (585, 757), (622, 790), (680, 805)], 805, 305)
    fig, axs = plt.subplots(1, 2, figsize=(2.75, 1.32), sharex=True)
    for a, P, L, s, t in zip(axs, (A, B), (La, Lb), ("(b)", "(c)"), ("trước\ntán xạ", "")):
        x = np.linspace(L[0, 0], L[-1, 0], 600); a.plot(x, PchipInterpolator(*L.T)(x), color=XANH, lw=1); a.plot(*P.T, "o", ms=2.8, color="k", clip_on=False, zorder=5)
        a.set(xlim=(-3, 60), ylim=(0, 1.08), yticks=[]); a.axvline(13.1, color=DO, lw=.8, ls="--"); a.text(.985, .98, s, transform=a.transAxes, ha="right", va="top")
        if t: a.text(24, .55, t, fontsize=7.5, va="center")
    axs[1].text(8.5, .78, r"$\lambda$", color=DO, ha="center", fontsize=8.5); axs[1].text(24.5, .85, r"$\lambda'$", ha="center", fontsize=8.5)
    axs[0].set_ylabel("Cường độ")
    for a in axs: a.set_xticks([0, 30, 60]); a.set_xticklabels(["6°30′", "7°", "7°30′"]); a.set_xlabel("Góc lệch")
    luu(fig, "ch1/figComptonData.pdf")

if __name__ == "__main__":
    for f in (vat_den, song_dung_nguyen_tu, cosxt, bo_song_4, bo_song_gauss, young, heisenberg, lan_toa, khoi_luong, nang_luong_bat_dinh, millikan, tia_x, compton): f()
