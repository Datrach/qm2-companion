"""Hình của các chương 1, 2, 3 vẽ mới hoặc vẽ lại. Chạy: python3 figures/revised/ch01_03.py"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
from figure_style import *
import figure_style
from pathlib import Path
figure_style.RA = figure_style.RA/"ch1"
from scipy import constants as C
h, c, k = C.h, C.c, C.k
from matplotlib.patches import Ellipse, Rectangle, Polygon, Circle

def sac(v):
    """Xanh nhạt dần: v = 1 đậm nhất. Chọn để sau khi đổi sang mực in, bốn đường có bốn sắc độ khác nhau."""
    a = np.array([0, .282, .47]); return tuple(1-min(1, .973*v if v < 1 else 1)*(1-a))

def vat_den():
    B = lambda l, T: 2*np.pi*h*c**2/l**5/np.expm1(h*c/(l*k*T)); l = np.linspace(.25, 6, 700)*1e-6
    fig, ax = plt.subplots(figsize=(3.0, 1.75)); Ts = [2000, 1800, 1600, 1400]; mau = [sac(v) for v in (1, .6, .36, .2)]
    for T, m in zip(Ts, mau):
        ax.plot(l*1e6, B(l, T)/1e11, color=m, lw=1.6); lm = 2.897772e-3/T; ax.plot(lm*1e6, B(lm, T)/1e11, "o", ms=3.2, color=DO, zorder=5)
    T = np.linspace(1250, 2090, 200); lm = 2.897772e-3/T; ax.plot(lm*1e6, B(lm, T)/1e11, ":", color=DO, lw=1.1)
    ax.text(1.55, 4.4, r"$\lambda_\mathrm{m}T=\mathrm{const}$", color=DO, ha="left", fontsize=7.5)
    ax.plot(l*1e6, 2*np.pi*c*k*2000/l**4/1e11, "--", color=NAU); ax.text(3.75, 4.15, "Rayleigh–Jeans\n(2000 K)", color=NAU, fontsize=7.5, va="center")
    ax.legend(handles=[plt.Line2D([], [], color=m, lw=1.6, label=f"{T} K") for T, m in zip(Ts, mau)], loc="center right", bbox_to_anchor=(1.03, .55), labelspacing=.25)
    ax.set(xlim=(0, 6), ylim=(0, 4.8), xlabel=r"bước sóng $\lambda$ (μm)", ylabel=r"$I(\lambda)$ ($10^{11}$ W/m$^3$)"); luu(fig, "figBlackBody.pdf")

def khong_gian_pha():
    fig, (a, b) = plt.subplots(1, 2, figsize=(4.2, 1.72)); W, H = 1.0, .72     # bán trục của mức E = h nu
    for n in np.linspace(.12, 4, 22): a.add_patch(Ellipse((0, 0), 2*W*n**.5, 2*H*n**.5, fc="none", ec=XANH, lw=.45))
    for n in (4, 3, 2, 1): b.add_patch(Ellipse((0, 0), 2*W*n**.5, 2*H*n**.5, fc=XANHN if n % 2 == 0 else "#F0C9C0", ec=XANH, lw=1.1, zorder=1+.1*(4-n)))
    for n in (1, 2, 3, 4):
        r = (n**.5+(n-1)**.5)/2 if n > 1 else .5; b.text(-W*r*.85, -H*r*.53, "$h$", ha="center", va="center", fontsize=8, zorder=6)
        t = np.radians(38); s = n**.5; b.annotate("", (W*s*np.cos(t-.1), H*s*np.sin(t-.1)), (W*s*np.cos(t), H*s*np.sin(t)), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=.8, mutation_scale=7, shrinkA=0, shrinkB=0), zorder=7)
    for n in (4, 1.9):
        t = np.radians(38); s = n**.5; a.annotate("", (W*s*np.cos(t-.1), H*s*np.sin(t-.1)), (W*s*np.cos(t), H*s*np.sin(t)), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=.8, mutation_scale=7, shrinkA=0, shrinkB=0))
    for q, s, t in ((a, "(a)", "vật lí cổ điển"), (b, "(b)", "giả thuyết của Planck")):
        q.set(xlim=(-2.45, 2.75), ylim=(-1.62, 2.35)); q.set_aspect("equal"); q.axis("off")
        for p0, p1 in (((-2.4, 0), (2.65, 0)), ((0, -1.58), (0, 1.85))): q.annotate("", p1, p0, arrowprops=dict(arrowstyle="-|>", color="k", lw=.7, mutation_scale=7, shrinkA=0, shrinkB=0), zorder=5)
        q.text(2.68, -.12, "$x$", ha="right", va="top"); q.text(.14, 1.88, "$p$", va="top"); q.text(-2.45, 2.4, s+"  "+t, va="top", fontsize=8)
    b.annotate("$E=h\\nu$", (-W*np.cos(.35), H*np.sin(.35)), (-2.3, 1.18), fontsize=7.5, va="center", ha="left", zorder=8, arrowprops=dict(arrowstyle="-", lw=.5, shrinkA=1, shrinkB=0))
    b.annotate("$E=4h\\nu$", (2*W*np.cos(.95), 2*H*np.sin(.95)), (1.5, 1.55), fontsize=7.5, va="center", ha="left", zorder=8, arrowprops=dict(arrowstyle="-", lw=.5, shrinkA=1, shrinkB=0))
    luu(fig, "figPhaSpace.pdf")

def nguyen_tu():
    """Ghép hai hình cũ thành một: hạt alpha qua nguyên tử Thomson, hạt alpha gần hạt nhân, mô hình hành tinh, quỹ đạo xoắn ốc."""
    from scipy.integrate import solve_ivp
    fig, (a, b, q, d) = plt.subplots(1, 4, figsize=(4.72, 1.5), width_ratios=(1.35, 1.35, 1.1, 1.15))
    a.add_patch(Circle((0, 0), 1, fc=DON, ec=DO, lw=.8))
    for y in np.linspace(-.75, .75, 6): a.annotate("", (1.45, y*1.03), (-1.4, y), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=.9, mutation_scale=6, shrinkA=0, shrinkB=0))
    for g, r in [(90, .355), (210, .355), (330, .355)]+[(g, .742) for g in range(30, 360, 60)]: a.plot(r*np.cos(np.radians(g)), r*np.sin(np.radians(g)), "o", ms=3.8, mfc=XANH, mec="white", mew=.5, zorder=4)
    for g in range(0, 360, 60): a.text(.6*np.cos(np.radians(g)), .6*np.sin(np.radians(g)), "+", color=DO, ha="center", va="center", fontsize=7.5, zorder=4)
    a.set(xlim=(-1.45, 1.5), ylim=(-1.5, 1.35))
    for p in (-1.2, -.5, -.12, .12, .5, 1.2):
        F = lambda t, z: [z[2], z[3], .5*z[0]/np.hypot(z[0], z[1])**3, .5*z[1]/np.hypot(z[0], z[1])**3]
        s = solve_ivp(F, (0, 40), [-14, p, np.sqrt(1-1/14), 0], rtol=1e-9, atol=1e-10, max_step=.05); x, y = s.y[:2]; m = (abs(x) < 3.1) & (abs(y) < 2.9); x, y = x[m], y[m]; b.plot(x, y, color=XANH, lw=.9)
        b.annotate("", (x[-1], y[-1]), (x[-6], y[-6]), arrowprops=dict(arrowstyle="-|>", color=XANH, lw=.9, mutation_scale=6, shrinkA=0, shrinkB=0))
    b.plot(0, 0, "o", color=DO, ms=4.5); b.plot([1.9, 2.9], [-2.45]*2, color="k", lw=1.2); b.text(2.4, -2.25, "30 fm", ha="center", va="bottom", fontsize=7.5); b.set(xlim=(-3.3, 3.3), ylim=(-3.25, 3.15))
    t = np.linspace(0, 2*np.pi, 300)
    for g, e in ((0, 30), (60, 150), (120, 20)):
        R = np.radians(g); E = lambda u: (1.1*np.cos(u)*np.cos(R)-.4*np.sin(u)*np.sin(R), 1.1*np.cos(u)*np.sin(R)+.4*np.sin(u)*np.cos(R)); q.plot(*E(t), color=XANH, lw=.8); q.plot(*E(np.radians(e)), "o", ms=4.2, mfc=XANH, mec="white", mew=.5, zorder=4)
    q.plot(0, 0, "o", color=DO, ms=5.5); q.set(xlim=(-1.2, 1.2), ylim=(-1.5, 1.35))
    d.plot(1.05*np.cos(t), 1.05*np.sin(t), ls=(0, (3, 2)), color=XAM, lw=.7); u = np.linspace(0, .9995, 4000); g = np.pi/2-2*np.pi*4.2*(1-np.sqrt(1-u)); r = 1.05*(1-u)**(1/3); d.plot(r*np.cos(g), r*np.sin(g), color=XANH, lw=.8)
    d.plot(0, 0, "o", color=DO, ms=5.5); d.plot(0, 1.05, "o", ms=4.2, mfc=XANH, mec="white", mew=.5, zorder=4)
    w = np.linspace(0, 1, 200); e = np.array([np.cos(.9), np.sin(.9)]); nn = np.array([-e[1], e[0]]); P = np.outer(1.12+.5*w, e)+np.outer(.07*np.sin(2*np.pi*4*w)*np.clip(6*(1-w), 0, 1), nn); d.plot(*P.T, color=DO, lw=.9); d.annotate("", (1.78*e[0], 1.78*e[1]), (1.6*e[0], 1.6*e[1]), arrowprops=dict(arrowstyle="-|>", color=DO, lw=.9, mutation_scale=6, shrinkA=0, shrinkB=0)); d.set(xlim=(-1.15, 1.3), ylim=(-1.5, 1.42))
    a.text(0, -1.12, "bán kính cỡ $10^{-10}$ m", ha="center", va="top", fontsize=7)
    for z, s in zip((a, b, q, d), "abcd"): z.set_aspect("equal"); z.axis("off"); z.set_title(f"({s})", fontsize=8.5, pad=1)
    luu(fig, "figNguyenTuCoDien.pdf")

def xoan_oc():
    R, e, me, e0 = C.Rydberg, C.e, C.m_e, C.epsilon_0; a0 = C.physical_constants["Bohr radius"][0]; re = e**2/(4*np.pi*e0*me*c**2); tau = a0**3/(4*re**2*c)
    f = lambda r: np.sqrt(e**2/(4*np.pi*e0*me*r**3))/2/np.pi; fig, (a, b) = plt.subplots(1, 2, figsize=(4.1, 1.5)); t = 1-np.linspace(0, 1, 2000)**3; r = (1-t)**(1/3)
    a.plot(t*tau*1e12, r, color=XANH); a.set(xlim=(0, 17), ylim=(0, 1.08), xlabel="thời gian (ps)", ylabel="$r/a_0$"); phay(a, "y")
    a.plot([tau*1e12], [0], "o", color=DO, ms=5, clip_on=False, zorder=5); a.annotate(r"$\tau=15{,}6$ ps", (tau*1e12, .02), (4.2, .14), color=DO, fontsize=8, arrowprops=dict(arrowstyle="-", color=DO, lw=.6))
    m = r > .02; b.semilogy(t[m]*tau*1e12, c/f(r[m]*a0)*1e9, color=XANH); b.set(xlim=(0, 17), ylim=(.1, 1500), xlabel="thời gian (ps)", ylabel="bước sóng (nm)"); b.set_yticks([.1, 1, 10, 100, 1000]); b.set_yticklabels(["0,1", "1", "10", "100", "1000"])
    for l in (656.5, 486.3, 434.2, 410.3, 121.6, 102.6): b.axhline(l, color=DO, lw=.6)
    b.text(17.5, 250, "các vạch\nđo được", color=DO, ha="left", va="center", fontsize=7.5); b.text(.6, 4, "tính theo\nvật lí cổ điển", color=XANH, fontsize=7.5, va="center")
    for ax, s in ((a, "(a)"), (b, "(b)")): ax.set_title(s, loc="left"); ax.set_xticks([0, 5, 10, 15])
    luu(fig, "figXoanOc.pdf")

def muc_nang_luong():
    from ch02_atom import mau_song, RH
    fig = plt.figure(figsize=(3.4, 2.8)); g = fig.add_gridspec(3, 1, height_ratios=[1, .1, .1], hspace=.03); a = fig.add_subplot(g[0]); E = lambda n: -13.6/n**2
    a.set(xlim=(0, 10), ylim=(-14.6, 1.6)); a.spines["bottom"].set_visible(False); a.set_xticks([]); a.set_yticks([-13.6, -10, -5, -3.4, 0]); a.set_yticklabels(["−13,6", "−10", "−5", "−3,4", "0"]); a.set_ylabel("năng lượng (eV)")
    for n in range(1, 9): a.plot([.2, 8.6], [E(n)]*2, color="k", lw=.9 if n < 4 else .5)
    a.axhspan(0, .55, xmin=.02, xmax=.86, color="#B8FFFF", lw=0); a.text(8.75, .5, "tự do", va="center", fontsize=7.5)
    for n in (1, 2, 3): a.text(8.75, E(n)-(.65 if n == 3 else 0), f"$n={n}$", va="center", fontsize=7.5)
    a.text(8.75, -.85, "$n=4,5,…$", va="center", fontsize=7.5)
    for ten, l, x0, m, vung in (("Lyman", 1, .5, "#0070A8", "tử ngoại"), ("Balmer", 2, 3.1, "#C2006B", "khả kiến"), ("Paschen", 3, 5.6, "#555555", "hồng ngoại")):
        for i, n in enumerate(range(l+1, l+6)): a.annotate("", (x0+.32*i, E(l)), (x0+.32*i, E(n)), arrowprops=dict(arrowstyle="-|>", color=m, lw=1, mutation_scale=6, shrinkA=0, shrinkB=0))
        if l == 1: a.text(x0+1.75, -8.3, ten+"\n"+vung, fontsize=8, va="center")
        if l == 2: a.text(x0+.6, E(2)-.35, ten+"\n"+vung, fontsize=8, ha="center", va="top")
        if l == 3: a.text(x0+.6, -4.0, ten+"\n"+vung, fontsize=8, ha="center", va="top"); a.plot([x0+.6]*2, [-1.75, -3.9], color="k", lw=.5)
    lam = [1e9/(RH*(1/4-1/n**2)) for n in range(3, 10)]; nen = np.array([mau_song(l) for l in np.linspace(380, 750, 1200)])[None]
    for q, ten in ((1, "hấp thụ"), (2, "phát xạ")):
        b = fig.add_subplot(g[q]); b.set(xlim=(380, 750), ylim=(0, 1), yticks=[]); [s.set_visible(False) for s in b.spines.values()]; b.set_ylabel(ten, rotation=0, ha="right", va="center")
        if q == 1: b.imshow(nen, extent=(380, 750, 0, 1), aspect="auto"); b.set_xticks([])
        else: b.set_facecolor("k"); b.set_xticks([410.3, 434.2, 486.3, 656.5]); b.set_xticklabels(["410", "434", "486", "656"]); b.get_xticklabels()[0].set_ha("right"); b.set_xlabel("bước sóng (nm)")
        for l in lam:
            if l > 382: b.axvline(l, color="k" if q == 1 else mau_song(l), lw=1.3)
    luu(fig, "figELevelInHydro.pdf")

def song_dung():
    fig, axs = plt.subplots(1, 4, figsize=(4.72, 1.2), width_ratios=(1, 1, 1, 1.25)); A = .2
    for a, n in zip(axs, (1, 2, 3, 5.3)):
        a.set_aspect("equal"); a.axis("off"); ho = n != int(n); f = np.linspace(0, 2*np.pi, 500); g = np.linspace(0, 2*np.pi, 1500); a.plot(np.cos(f), np.sin(f), color="k", lw=.6, ls=":")
        for d, ls, lw in ((1, "-", 1.2), (-1, (0, (3, 1.6)), .8))[:1 if ho else 2]:
            r = 1+d*A*np.sin(n*g+(np.pi/2 if n == 1 else 0)-(.94 if ho else 0)); a.plot(r*np.cos(g), r*np.sin(g), color=DO, lw=lw, ls=ls)
            if ho: a.plot([r[0], r[-1]], [0, 0], "o-", color=XANH, ms=3, lw=1, zorder=6)
        if ho: a.text(0, 0, "$n=5{,}3$", ha="center", va="center", fontsize=8); a.text(1.42, 0, "không\nkhép kín", fontsize=7.5, color=XANH, va="center", ha="left")
        else:
            a.text(0, 0, f"$n={n}$", ha="center", va="center", fontsize=8); t = np.linspace(-np.pi/n, np.pi/n, 200)*(.985 if n == 1 else 1); q = 1.36; a.plot(q*np.cos(t), q*np.sin(t), color=XANH, lw=.9)
            for u in (0, -1): a.plot([(q-.09)*np.cos(t[u]), (q+.09)*np.cos(t[u])], [(q-.09)*np.sin(t[u]), (q+.09)*np.sin(t[u])], color=XANH, lw=.9)
            a.text(q+.1, 0, r"$\lambda$", color=XANH, va="center", fontsize=8.5)
        a.set_xlim(-1.45, 2.45 if ho else 1.75); a.set_ylim(-1.47, 1.47)
    luu(fig, "figStandingWaveInAtom.pdf")

def bo_song_4():
    x = np.linspace(-60, 60, 12000); Q = lambda q: sum(np.cos(i*x) for i in q); f1 = Q([5, 5.25]); f2 = Q([4.75, 4.875, 5, 5.125, 5.25]); f3 = Q(4.8125+.0625*np.arange(7)); f = [f1, f2, f3, f1+f2+f3]
    env = [2*abs(np.cos(.125*x)), abs(np.sin(5*.0625*x)/np.sin(.0625*x+1e-12)), abs(np.sin(7*.03125*x)/np.sin(.03125*x+1e-12))]; fig, axs = plt.subplots(2, 2, figsize=(4.72, 1.9), sharex=True)
    for i, (a, y) in enumerate(zip(axs.flat, f)):
        a.plot(x, y, color=DO if i == 3 else XANH, lw=.45)
        if i < 3: a.plot(x, env[i], color="k", lw=.7); a.plot(x, -env[i], color="k", lw=.7)
        M = abs(y).max()*1.15; a.set(ylim=(-M, M), xlim=(-60, 60)); a.set_title(["(a) $f_1$", "(b) $f_2$", "(c) $f_3$", "(d) $f_4=f_1+f_2+f_3$"][i], loc="left"); a.set_xticks([-50, -25, 0, 25, 50])
        if i > 1: a.set_xlabel("$x$")
    luu(fig, "figWavePack.pdf")

def bo_song_gauss():
    fig, axs = plt.subplots(2, 2, figsize=(3.5, 1.95)); K = np.linspace(0, 10, 500); x = np.linspace(-6, 6, 1500)
    for r, s in enumerate((.45, 1.1)):
        a, b = axs[r]; A = np.exp(-(K-5)**2/2/s**2); a.fill_between(K, A, color=XANHN, alpha=.6, lw=0); a.plot(K, A, color=XANH); G = np.exp(-(x*s)**2/2); b.plot(x, G*np.cos(5*x), color=XANH, lw=1); b.plot(x, G, "--", color=DO, lw=.9); b.plot(x, -G, "--", color=DO, lw=.9)
        h1 = np.exp(-.25); D = s/np.sqrt(2); X = 1/s/np.sqrt(2); a.annotate("", (5, h1), (5+D, h1), arrowprops=dict(arrowstyle="<|-|>", lw=.9, shrinkA=0, shrinkB=0, mutation_scale=7)); a.text(5+D+.25, h1+.03, r"$\Delta k$")
        a.plot([5, 5], [0, 1], ":", color=XAM, lw=.8); b.plot([0, 0], [0, 1], ":", color=XAM, lw=.8); b.annotate("", (0, 1.16), (X, 1.16), arrowprops=dict(arrowstyle="<|-|>", lw=.9, shrinkA=0, shrinkB=0, mutation_scale=7)); b.text(X+.25, 1.12, r"$\Delta x$"); b.plot([X]*2, [h1, 1.16], ":", color=XAM, lw=.8)
        a.set(xlim=(0, 10.3), ylim=(0, 1.3)); b.set(xlim=(-6, 6.6), ylim=(-1.15, 1.45)); b.spines["bottom"].set_position(("data", 0)); truc(a); truc(b)
        a.text(5, -.06, "$k_0$", ha="center", va="top"); a.text(10.3, -.06, "$k$", va="top", ha="right"); a.text(.55, 1.32, "$A(k)$", va="top"); b.text(6.5, -.16, "$x$", va="top", ha="right"); b.text(-5.55, 1.5, r"$\psi(x)$", va="top")
    luu(fig, "figWavePackage.pdf")

def lan_toa():
    fig, (a, b) = plt.subplots(1, 2, figsize=(3.9, 1.55), width_ratios=(1.1, 1)); x = np.linspace(-4, 26, 1500)
    for T, m, ls in ((0, XANH, "-"), (2, DO, "--"), (4, NAU, "-.")): s = np.sqrt(1+(T/2)**2); a.plot(x, np.exp(-(x-5*T)**2/2/s**2)/s, ls, color=m); a.text(5*T, 1/s+.04, ["$t=0$", "$t=t_1$", "$t=2t_1$"][T//2], ha="center", color=m)
    a.set(xlim=(-4, 28), ylim=(0, 1.2), ylabel=r"$|\psi|^2$"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("$x$", loc="right"); chu(a, "(a)", .08); hb = C.hbar; D = np.logspace(-10.3, -3, 50)
    for m, col, ls in ((9.109e-31, XANH, "-"), (1.197e-24, DO, "--"), (1e-15, NAU, "-.")): b.loglog(D, 2*np.sqrt(3)*m*D**2/hb, ls, color=col)
    b.text(3e-6, 3e-15, "điện tử", color=XANH); b.text(1.5e-5, 2e4, "C$_{60}$", color=DO); b.text(1.3e-10, 3e9, "hạt bụi 1 pg", color=NAU, fontsize=7.5)
    b.axhline(3.156e7*4.5e9, color=XAM, lw=.7, ls=":"); b.text(9e-4, 1.2e18, "tuổi Trái Đất", ha="right", fontsize=7.5, color=XAM)
    b.set(xlim=(5e-11, 1e-3), ylim=(1e-17, 1e22), xlabel=r"$\Delta x_0$ (m)", ylabel="thời gian (s)"); b.set_yticks([1e-15, 1e-5, 1e5, 1e15]); b.set_xticks([1e-10, 1e-8, 1e-6, 1e-4]); b.minorticks_off(); chu(b, "(b)", .08); luu(fig, "figLanToa.pdf")

def young():
    fig = plt.figure(figsize=(3.35, 1.72)); a = fig.add_axes([0, 0, .8, 1]); a.set(xlim=(-2.3, 6.9), ylim=(-2.6, 3.1)); a.axis("off"); a.set_aspect("equal", adjustable="box")
    lam, d = .36, 1.5; X, Y = np.meshgrid(np.linspace(0, 5, 900), np.linspace(-2.4, 2.4, 860)); r1 = np.hypot(X, Y-d/2); r2 = np.hypot(X, Y+d/2); q = 2*np.pi/lam; W = np.cos(q*r1)/np.sqrt(r1+.35)+np.cos(q*r2)/np.sqrt(r2+.35)
    a.imshow(W, extent=(0, 5, -2.4, 2.4), origin="lower", cmap=HAIDAU, vmin=-2.1, vmax=2.1, alpha=.85, interpolation="bilinear")
    for x in np.arange(-2.05, -.05, lam): a.plot([x, x], [-2.1, 2.1], color=XANH, lw=1.1)
    for y0, y1 in ((-2.4, -d/2-.09), (-d/2+.09, d/2-.09), (d/2+.09, 2.4)): a.fill_between([-.07, .07], y0, y1, color="k", lw=0)
    a.fill_between([5, 5.08], -2.4, 2.4, color="k", lw=0); y = np.linspace(-2.4, 2.4, 1200); I = np.cos(q*(np.hypot(5, y-d/2)-np.hypot(5, y+d/2))/2)**2; a.plot(5.15+1.1*I, y, color=DO, lw=1.2)
    a.annotate("", (-.42, d/2), (-.42, -d/2), arrowprops=dict(arrowstyle="<|-|>", lw=.8, shrinkA=0, shrinkB=0, mutation_scale=7)); a.text(-.5, 0, "$a$", ha="right", va="center", bbox=dict(fc="w", ec="none", pad=.8))
    for y0, s in ((d/2+.13, "S$_1$"), (-d/2-.36, "S$_2$")): a.text(.16, y0, s, bbox=dict(fc="w", ec="none", pad=.6, alpha=.85), fontsize=7.5)
    fig.canvas.draw(); q0 = fig.transFigure.inverted().transform(a.transData.transform([(5, -2.4), (5, 2.4), (5, 2.55), (5.2, 2.55)])); b = fig.add_axes([.83, q0[0][1], .15, q0[1][1]-q0[0][1]]); b.imshow(np.tile(I[:, None], (1, 60)), cmap="Greys_r", aspect="auto", origin="lower"); b.set_xticks([]); b.set_yticks([])
    yy = q0[2][1]
    for xx, s, ha, m in ((q0[0][0]+.005, "màn", "right", "k"), (q0[3][0]-.005, "cường độ", "left", DO), (.905, "ảnh trên màn", "center", "k")): fig.text(xx, yy, s, ha=ha, va="baseline", color=m, fontsize=7.5)
    luu(fig, "figYoungDif.pdf")

def heisenberg():
    fig, a = plt.subplots(figsize=(3.3, 1.3)); x = np.linspace(.2, 4, 400); y = .5/x; a.fill_between(x, y, 2.2, color=XANHN, alpha=.75, lw=0); a.plot(x, y, color=XANH, lw=1.8)
    a.set(xlim=(0, 4), ylim=(0, 2.2)); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(r"$\Delta x$", loc="right"); a.set_ylabel(r"$\Delta p_x$", loc="top", rotation=0, labelpad=2)
    a.text(2.5, 1.35, "Trạng thái được phép\n"+r"$\Delta x\,\Delta p_x\geq\hbar/2$", ha="center", color=XANH)
    for s in (.45, 1.1): a.plot(1/s/2**.5, s/2**.5, "o", ms=4.5, color=DO, zorder=5)
    a.annotate("Không có trạng thái nào\n"+r"$\Delta x\,\Delta p_x<\hbar/2$", (.42, .35), (-.25, .35), ha="right", va="center", color=DO, fontsize=7.5, annotation_clip=False, arrowprops=dict(arrowstyle="-|>", color=DO, lw=.7, mutation_scale=7)); luu(fig, "figHeisenberg.pdf")

def tem_sem():
    """Đường biên của chùm điện tử. Thấu kính từ luôn hội tụ, nên ở mỗi thấu kính biên của chùm chỉ bẻ về phía trục."""
    fig, a = plt.subplots(figsize=(4.6, 2.75)); a.axis("off"); a.set(xlim=(-3.15, 6.6), ylim=(-.15, 5.75))
    def ong(x, y, w=.5):
        for s in (-1, 1):
            l = x+s*w-(.34 if s < 0 else 0); a.add_patch(Rectangle((l, y-.17), .34, .34, fc="none", ec="k", lw=.8)); a.plot([l, l+.34], [y-.17, y+.17], "k", lw=.5); a.plot([l, l+.34], [y+.17, y-.17], "k", lw=.5)
    def sung(x): a.add_patch(Polygon([(x-.28, 5.4), (x+.28, 5.4), (x+.07, 5.0), (x-.07, 5.0)], fc="none", ec="k", lw=1))
    def tia(x, P, m=XANH, al=.18, lw=.9, tam=0):
        P = np.array(P, float); q = np.zeros(len(P))+tam; a.fill_betweenx(P[:, 0], x+q-P[:, 1], x+q+P[:, 1], color=m, alpha=al, lw=0)
        for s in (-1, 1): a.plot(x+q+s*P[:, 1], P[:, 0], color=m, lw=lw)
    def ten(x, y, s, ha, x1): a.text(x, y, s, ha=ha, va="center", fontsize=7.5); a.plot([x+(.06 if ha == "right" else -.06), x1], [y, y], color=XAM, lw=.5)
    # (a) TEM: chiếu chùm song song qua mẫu, vật kính hội tụ tại mặt phẳng tiêu sau, kính trung gian và kính phóng phóng to ảnh
    sung(0); tia(0, [(5.0, 0), (4.35, .26), (3.05, .26), (2.5, 0), (1.95, .26), (1.5, 0), (.14, .8)])
    for y in (4.35, 3.05, 1.95): ong(0, y)
    a.add_patch(Rectangle((-.55, 3.55), 1.1, .08, fc=DO, ec="none", zorder=4)); a.add_patch(Rectangle((-.95, .0), 1.9, .13, fc="k", ec="none"))
    a.plot([-.55, .55], [2.5, 2.5], color="k", lw=.7)
    for y, s, x1 in ((5.2, "súng điện tử", -.3), (4.35, "thấu kính hội tụ", -.9), (3.59, "mẫu mỏng", -.6), (3.05, "vật kính", -.9), (2.5, "mặt phẳng nhiễu xạ", -.6), (1.95, "kính trung gian\nvà kính phóng", -.9), (.07, "màn huỳnh quang\nhoặc cảm biến", -1.0)): ten(-1.2, y, s, "right", x1)
    # (b) SEM: hai tầng cuộn quét làm chùm tia quay quanh tâm của vật kính, vật kính hội tụ chùm tia trên mặt mẫu
    X = 3.3; sung(X); yL, yS = 1.95, .8
    tia(X, [(5.0, 0), (4.35, .26), (3.75, 0), (yL, .26), (yS, 0)])
    Y = np.array([3.1, 2.55, yL, yS]); r = .26*(3.75-Y)/(3.75-yL); r[-1] = 0; k = .42/(yL-yS); tia(X, np.c_[Y, r], m=XAM, al=.10, lw=.6, tam=np.array([0, -k*(2.55-yL), 0, .42]))
    ong(X, 4.35); ong(X, yL)
    for y in (3.1, 2.55):
        for s in (-1, 1): a.add_patch(Rectangle((X+s*.6-(.2 if s < 0 else 0), y-.13), .2, .26, fc="none", ec=DO, lw=1.1))
    a.add_patch(Rectangle((X-.85, .25), 1.7, .55, fc="none", ec="k", lw=1)); a.annotate("", (X-.5, .6), (X+.5, .6), arrowprops=dict(arrowstyle="<|-|>", color="k", lw=.7, mutation_scale=6, shrinkA=0, shrinkB=0))
    a.add_patch(Polygon([(X+1.02, 1.2), (X+1.3, 1.42), (X+1.3, .92), (X+1.06, .98)], fc="none", ec="k", lw=1))
    for p in ((1.0, 1.02), (.98, 1.18)): a.annotate("", (X+p[0], p[1]), (X+.05, .84), arrowprops=dict(arrowstyle="-|>", color=DO, lw=.9, mutation_scale=6, shrinkA=0, shrinkB=0, connectionstyle="arc3,rad=-.3"))
    for y, s, x1 in ((5.2, "súng điện tử", .3), (4.35, "thấu kính hội tụ", .9), (2.825, "hai tầng\ncuộn quét", .98), (1.95, "vật kính", .9), (1.17, "cảm biến điện tử\nthứ cấp", 1.34), (.52, "mẫu dày", .9)): ten(X+1.5, y, s, "left", X+x1)
    a.plot([X+.9, X+.98, X+.98, X+.9], [3.1, 3.1, 2.55, 2.55], color=XAM, lw=.5)
    a.text(0, 5.52, "(a) TEM", ha="center", va="bottom", fontsize=8.5); a.text(X, 5.52, "(b) SEM", ha="center", va="bottom", fontsize=8.5); luu(fig, "figTEMSEM.pdf")

if __name__ == "__main__":
    F = dict(vat_den=vat_den, khong_gian_pha=khong_gian_pha, nguyen_tu=nguyen_tu, xoan_oc=xoan_oc, muc_nang_luong=muc_nang_luong, song_dung=song_dung, bo_song_4=bo_song_4, bo_song_gauss=bo_song_gauss, lan_toa=lan_toa, young=young, heisenberg=heisenberg, tem_sem=tem_sem)
    import os
    for f in (os.environ.get("HINH", "").split() or F): F[f]()
