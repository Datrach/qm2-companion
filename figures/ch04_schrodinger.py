"""Các hình của chương 4. Chạy: python3 ch04_schrodinger.py [tên hàm ...]"""
import sys
from figure_style import *
from scipy.constants import h, c, hbar, m_e, m_p, e, epsilon_0, pi, alpha, k as kB
from scipy.special import hermite, factorial, expit
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ke = e**2/4/pi/epsilon_0
MM = 1/25.4                       # các cỡ hình dưới đây ghi theo milimet, thu nhỏ theo bảng của hội đồng 12/2026

def ho_the():
    fig, ax = plt.subplots(1, 3, figsize=(118*MM, 37*MM), gridspec_kw=dict(wspace=.22))   # để ba hình cách xa nhau
    for a in ax: a.spines["bottom"].set_visible(False); a.spines["left"].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.set(xlim=(-.55, 1.55), ylim=(-.22, 1.25))
    a, b, d = ax
    for x0, x1 in ((-.55, 0), (1, 1.55)): a.fill_between([x0, x1], 0, 1.12, color=XANHN, lw=0)
    a.plot([0, 0, 1, 1], [1.12, 0, 0, 1.12], color=XANH); a.text(-.29, .6, r"$V=\infty$", ha="center", fontsize=7.5); a.text(1.29, .6, r"$V=\infty$", ha="center", fontsize=7.5); a.text(.5, .06, "$V=0$", ha="center")
    for x0, x1 in ((-.55, 0), (1, 1.55)): b.fill_between([x0, x1], 0, .75, color=XANHN, lw=0)
    b.plot([-.55, 0, 0, 1, 1, 1.55], [.75, .75, 0, 0, .75, .75], color=XANH); b.text(-.27, .8, "$V_0$", ha="center", va="bottom"); b.plot([0, 1], [.4, .4], "--", color=DO, lw=1); b.text(.5, .44, "$E<V_0$", ha="center", color=DO)
    d.fill_between([.2, .8], 0, .75, color=XANHN, lw=0); d.plot([-.55, .2, .2, .8, .8, 1.55], [0, 0, .75, .75, 0, 0], color=XANH); d.text(.5, .8, "$V_0$", ha="center", va="bottom")
    d.annotate("", (.17, .4), (-.5, .4), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.1, shrinkA=0, shrinkB=0)); d.text(-.2, .45, "$E$", color=DO, ha="center"); d.annotate("", (1.5, .4), (.85, .4), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.1, ls="--", shrinkA=0, shrinkB=0))
    for q, L in ((a, ((0, "0"), (1, "$L$"))), (b, ((0, "$-L$"), (1, "$L$"))), (d, ((.2, "0"), (.8, "$L$")))):
        for x, s in L: q.text(x, -.03, s, ha="center", va="top")
    for x, s in ((-.42, "vùng 2"), (.5, "vùng 1"), (1.42, "vùng 2")): b.text({-.42: -.275, .5: .5, 1.42: 1.275}[x], .12 if x == .5 else .3, s, ha="center", fontsize=7)
    for x, s in ((-.2, "1"), (.5, "2"), (1.2, "3")): d.text(x, .1, "vùng "+s, ha="center", fontsize=7)
    for q, s in zip(ax, "abc"): q.set_title(f"({s})")
    luu(fig, "ch1/figInftyWell.pdf")

def loai_nghiem():
    """Mỗi điều kiện loại bớt nghiệm: phương trình, điều kiện biên, trạng thái đầu, phép đo."""
    fig, ax = plt.subplots(1, 4, figsize=(120*MM, 40*MM), gridspec_kw=dict(wspace=.12)); a, b, d, g = ax; x = np.linspace(0, 1, 300)
    for k, f, A in ((4.1, .5, .9), (7.4, 1.4, .8), (2.2, 2.3, 1.), (9.7, -.6, .7), (5.6, 3.6, .85)): a.plot(x, A*np.sin(k*x+f), color=XANH, lw=.9, alpha=.75)
    for n, c_, l in ((1, XANH, "-"), (2, DO, "--"), (3, LUC, "-."), (4, XAM, ":")): b.plot(x, np.sin(n*pi*x), color=c_, ls=l, lw=1.1)
    d.plot(x, np.where(x < .5, np.sin(2*pi*x), 0), color=XANH)
    P = [.5 if n == 2 else (32/pi**2/(n*n-4)**2 if n % 2 else 0) for n in range(1, 6)]; print(P)
    g.bar(range(1, 6), P, width=.62, color=[XANHN, XANHN, DO, XANHN, XANHN], edgecolor=XANH, lw=.7); g.annotate("kết quả\nlần đo này", (3.05, P[2]+.01), (4.15, .36), ha="center", va="center", fontsize=7, color=DO, linespacing=.95, arrowprops=dict(arrowstyle="-|>", color=DO, lw=.7, shrinkA=0, shrinkB=0))
    for q, t_ in zip(ax, ("(a) phương trình", "(b) điều kiện biên", "(c) trạng thái đầu", "(d) phép đo")): q.set_title(t_, fontsize=8)
    for q in (a, b, d): q.axhline(0, color="k", lw=.5); q.set(xlim=(0, 1), ylim=(-1.12, 1.12)); q.set_xticks([0, 1]); q.set_xticklabels(["0", "$L$"]); q.set_yticks([]); q.spines["right"].set_visible(True)
    g.set(ylim=(0, .56), xlim=(.4, 5.6), ylabel="$|c_n|^2$"); g.set_xticks(range(1, 6)); g.set_yticks([0, .5]); g.set_yticklabels(["0", "0,5"]); g.yaxis.labelpad = -6
    for q, s_ in zip(ax, ("vô số nghiệm,\n$E$ tuỳ ý", "vẫn vô số nghiệm,\n$E_1,E_2,E_3,\\ldots$", "một nghiệm duy nhất\n$\\Psi(x,t)$", "một kết quả,\nkhông định trước")): q.set_xlabel(s_, fontsize=7.5, labelpad=2)
    luu(fig, "ch1/figLoaiNghiem.pdf")

def song_dung_t():
    fig, ax = plt.subplots(1, 3, figsize=(95*MM, 34*MM), sharey=True); x = np.linspace(0, 1, 300)
    for n, a in zip((1, 2, 3), ax):
        y = np.sin(n*pi*x)
        for t in np.linspace(0, pi, 9)[1:-1]: a.plot(x, y*np.cos(t), color=XAM, lw=.6)
        a.plot(x, y, color=XANH); a.plot(x, -y, color=DO, ls="--"); a.axhline(0, color="k", lw=.5)
        a.set_xticks([0, 1]); a.set_xticklabels(["0", "$L$"]); a.set_yticks([]); a.set_xlim(0, 1); a.set_title(f"$n={n}$"); a.spines["left"].set_visible(False)
    ax[0].set_ylabel(r"$\mathrm{Re}\,\Psi$"); luu(fig, "ch1/fig4PsiT.pdf")

def muc_nang_luong():
    fig, ax = plt.subplots(1, 3, figsize=(92*MM, 40*MM), width_ratios=(1, 1, 1.25)); a, b, d = ax
    a.plot([0, 0, 1, 1], [27, 0, 0, 27], color=XANH)
    for n in range(1, 6): a.plot([0, 1], [n*n]*2, color=DO, lw=1); a.text(1.06, n*n, f"$n={n}$", va="center", fontsize=7.5)
    a.set(xlim=(-.1, 1.6), ylim=(-1, 28)); a.set_title(r"(a) $E_n\propto n^2$")
    x = np.linspace(-1, 1, 200); b.plot(x, 6.3*x*x, color=XANH)
    for v in range(6): w = np.sqrt((v+.5)/6.3); b.plot([-w, w], [v+.5]*2, color=DO, lw=1); b.text(w+.07, v+.5, f"$v={v}$", va="center", fontsize=7.5)
    b.set(xlim=(-1.1, 1.6), ylim=(-.25, 6.5)); b.set_title(r"(b) $E_v\propto v+1/2$")
    # (c) V=-1/|r|, E_n=-1/2n^2, mỗi vạch dừng đúng ở điểm quay r=2n^2
    r = np.linspace(1.2, 23, 900)
    for q in (1, -1): d.plot(q*r, -1/r, color=XANH)
    for n in (1, 2, 3): d.plot([-2*n*n, 2*n*n], [-.5/n**2]*2, color=DO, lw=1); d.text((3.2, 10, 23.8)[n-1], (-.5, -.142, -.062)[n-1], f"$n={n}$", va="center", fontsize=7.5)
    d.axhline(0, color=XAM, lw=.7, ls="--"); d.text(-23, .012, "$E=0$", va="bottom", fontsize=7.5, color=XAM)
    d.set(xlim=(-23.5, 36), ylim=(-.78, .09)); d.set_title(r"(c) $E_n\propto -1/n^2$")
    for q in ax: q.set_xticks([]); q.set_yticks([]); q.spines["bottom"].set_visible(False)
    a.set_ylabel("$E$"); luu(fig, "ch1/figEnergyInWells.pdf")

def ham_song_ho():
    fig, ax = plt.subplots(1, 2, figsize=(NHO*RONG, 1.95)); x = np.linspace(0, 1, 400)
    for n in range(1, 5):
        for a, y, m in ((ax[0], np.sin(n*pi*x), XANH), (ax[1], np.sin(n*pi*x)**2, DO)):
            z = 2.2*n; s = .85 if a is ax[0] else 1.5
            a.plot([0, 1], [z, z], color=XAM, lw=.5); a.plot(x, z+s*y, color=m); a.fill_between(x, z, z+s*y, color=m, alpha=.13, lw=0); a.text(1.05, z, f"$n={n}$", va="center", fontsize=8)
    for a, s in zip(ax, (r"(a) $\psi_n(x)$", r"(b) $|\psi_n(x)|^2$")):
        a.plot([0, 0], [1, 11], color="k", lw=1.6); a.plot([1, 1], [1, 11], color="k", lw=1.6); a.set(xlim=(-.02, 1.2), ylim=(1, 11)); a.set_title(s); a.set_xticks([0, .5, 1]); a.set_xticklabels(["0", "$L/2$", "$L$"]); a.set_yticks([]); a.spines["left"].set_visible(False)
    luu(fig, "ch1/figPsiFreeElecInWell.pdf")

def truc_giao():
    fig, ax = plt.subplots(2, 3, figsize=(97*MM, 48*MM), sharex=True, sharey=True); x = np.linspace(0, 1, 500)
    for a, (i, j) in zip(ax.flat, ((1, 1), (2, 2), (3, 3), (1, 2), (1, 3), (2, 4))):
        y = 2*np.sin(i*pi*x)*np.sin(j*pi*x); a.axhline(0, color="k", lw=.6); a.plot(x, y, color="k", lw=.9)
        a.fill_between(x, 0, np.where(y > 0, y, 0), color=XANH, alpha=.4, lw=0); a.fill_between(x, 0, np.where(y < 0, y, 0), color=DO, alpha=.4, lw=0, hatch="////", edgecolor=DO)
        a.set_title(rf"$\psi_{i}\psi_{j}$, diện tích bằng {1 if i == j else 0}", fontsize=7.6); a.set_xticks([0, 1]); a.set_xticklabels(["0", "$L$"]); a.set_yticks([]); a.set(xlim=(0, 1), ylim=(-2.2, 2.2))
    luu(fig, "ch1/figQwellOrthnormal.pdf")

def lac():
    x = np.linspace(0, 1, 400); p1, p2 = np.sqrt(2)*np.sin(pi*x), np.sqrt(2)*np.sin(2*pi*x)
    fig, (a, b) = plt.subplots(1, 2, figsize=(94*MM, 47*MM), width_ratios=(1.3, 1), gridspec_kw=dict(wspace=.05))
    for t, m, l in ((0, XANH, "-"), (.25, XAM, ":"), (.5, DO, "--")): a.plot(x, .5*(p1**2+p2**2)+p1*p2*np.cos(2*pi*t), color=m, ls=l, label={0: "$t=0$", .25: "$t=T/4$", .5: "$t=T/2$"}[t])
    a.set(xlim=(0, 1), ylim=(0, 4.3), ylabel=r"$|\Psi|^2$ (đơn vị $1/L$)"); a.set_xticks([0, .5, 1]); a.set_xticklabels(["0", "$L/2$", "$L$"]); a.legend(loc="upper center", ncol=3, handlelength=1.3, columnspacing=.7, handletextpad=.3, borderaxespad=0, fontsize=7.2); a.set_title("(a)")
    t = np.linspace(0, 2, 300); b.plot(t, .5-16/9/pi**2*np.cos(2*pi*t), color=XANH); b.axhline(.5, color=XAM, lw=.6, ls=":")
    b.set(xlim=(0, 2), ylim=(0, 1), xlabel="$t/T$", ylabel=r"$\langle x\rangle/L$"); b.set_yticks([0, .5, 1]); b.set_yticklabels(["0", "0,5", "1"]); b.set_xticks([0, 1, 2]); b.set_title("(b)"); luu(fig, "ch1/figLacTrongHo.pdf")

def ho_huu_han():
    A2 = 20; A = np.sqrt(A2); fig, (a, b) = plt.subplots(1, 2, figsize=(NHO*RONG+.15, 1.85)); z = np.linspace(.001, A, 3000)
    t1 = z*np.tan(z); t2 = -z/np.tan(z); t1[(t1 < 0)] = np.nan; t2[(t2 < 0)] = np.nan
    a.plot(z, t1, color=XANH, label=r"$\xi\tan\xi$"); a.plot(z, t2, color=LUC, ls="--", label=r"$-\xi\cot\xi$"); a.plot(z, np.sqrt(A2-z*z), color=DO, ls="-.", label=r"$\sqrt{A^2-\xi^2}$")
    f = (lambda q: q*np.tan(q)-np.sqrt(A2-q*q), lambda q: -q/np.tan(q)-np.sqrt(A2-q*q))
    xi = [brentq(f[0], .1, 1.5), brentq(f[1], 1.6, 3.1), brentq(f[0], 3.2, 4.4)]
    for i, q in enumerate(xi): a.plot(q, np.sqrt(A2-q*q), "o", color="k", ms=4); a.text((1.92, 2.45, 4.02)[i], np.sqrt(A2-q*q)-(-.62, .22, -.35)[i], rf"$\xi_{i+1}$", ha="right" if i < 2 else "left", va="top")
    a.set(xlim=(0, 6.2), ylim=(0, 7), xlabel=r"$\xi$"); a.set_title("(a)", x=-.05); a.set_xticks(range(6)); a.text(1.25, 7.2, r"$\xi\tan\xi$", ha="center", fontsize=7.5, color=XANH); a.text(2.95, 7.2, r"$-\xi\cot\xi$", ha="center", fontsize=7.5, color=LUC); a.text(4.62, 1.0, r"$\sqrt{A^2-\xi^2}$", fontsize=7.5, color=DO)
    x = np.linspace(-2, 2, 800); b.plot([-2, -1, -1, 1, 1, 2], [A2, A2, 0, 0, A2, A2], color="k", lw=1)
    b.axvspan(-2, -1, color=XANHN, alpha=.45, lw=0); b.axvspan(1, 2, color=XANHN, alpha=.45, lw=0)
    for i, q in enumerate(xi):
        g = np.cos if i != 1 else np.sin; K = np.sqrt(A2-q*q); y = np.where(abs(x) < 1, g(q*x), g(q)*np.exp(-K*(abs(x)-1))*(1 if i != 1 else np.sign(x)))
        b.plot([-1, 1], [q*q]*2, color=XAM, lw=.5, ls=":"); b.plot(x, q*q+2.3*y, color=(XANH, LUC, DO)[i], ls=("-", "--", "-.")[i]); b.text(-1.95, q*q+.5, f"$E_{i+1}$", fontsize=8)
    b.set(xlim=(-2, 2), ylim=(-2, 22.5)); b.set_xticks([-1, 0, 1]); b.set_xticklabels(["$-L$", "0", "$L$"]); b.set_yticks([0, A2]); b.set_yticklabels(["0", "$V_0$"]); b.set_title("(b)"); luu(fig, "ch1/figFiniteWellTan.pdf")

def rao_the():
    fig, (a, b) = plt.subplots(1, 2, figsize=(100*MM, 48*MM)); ep = np.linspace(.001, 4, 3001)
    for v, m, l in ((1, XAM, ":"), (10, XANH, "-"), (100, DO, "--")):
        q = np.sqrt(v*(ep-1)+0j); s = (np.sin(q)**2).real; T = 1/(1+s/(4*ep*(ep-1)+1e-15)); a.plot(ep, T, color=m, ls=l, lw=1.1, label=f"$v={v}$")
    a.axvline(1, color="k", lw=.5); a.set(xlim=(0, 4), ylim=(0, 1.05), xlabel=r"$\epsilon=E/V_0$", ylabel="$T$"); a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "0,5", "1"]); a.legend(loc="lower right"); a.set_title("(a)")
    k1, V0 = 5., 45.; kp = np.sqrt(V0-k1**2+0j).real; L = .45; ex = np.exp
    M = np.array([[-1, 1, 1, 0], [1j*k1, kp, -kp, 0], [0, ex(kp*L), ex(-kp*L), -ex(1j*k1*L)], [0, kp*ex(kp*L), -kp*ex(-kp*L), -1j*k1*ex(1j*k1*L)]]); r, cc, dd, t = np.linalg.solve(M, [1, 1j*k1, 0, 0])
    x = np.linspace(-2.6, 2.6, 1500); y = np.where(x < 0, ex(1j*k1*x)+r*ex(-1j*k1*x), np.where(x < L, cc*ex(kp*x)+dd*ex(-kp*x), t*ex(1j*k1*x))).real*1.0
    b.fill_between([0, L], -2, 2.6, color=XANHN, lw=0); b.plot(x[x <= 0], y[x <= 0], color=XANH); b.plot(x[(x >= 0) & (x <= L)], y[(x >= 0) & (x <= L)], color=DO); b.plot(x[x >= L], y[x >= L], color=XANH); b.axhline(0, color="k", lw=.5)
    b.text(-1.3, 2.25, "sóng tới và\nsóng phản xạ", ha="center", va="center", fontsize=7.5); b.text(1.55, 1.2, "sóng truyền qua", ha="center", fontsize=7.5); b.set(xlim=(-2.6, 2.6), ylim=(-2, 2.8), ylabel=r"$\mathrm{Re}\,\psi$"); b.set_xticks([0, L]); b.set_xticklabels(["0", "$L$"]); b.set_yticks([]); b.set_title("(b)"); luu(fig, "ch1/fig1DWellTrans.pdf")

def bo_song_rao():
    """Bó sóng gặp rào thế, đơn vị hbar = m = 1. Hàng trên là ba thời điểm, hàng dưới phóng to lúc đang ở rào và bản đồ x-t."""
    N = 4096; X = 200.; x = np.linspace(-X, X, N, endpoint=False); dx = x[1]-x[0]; q = 2*pi*np.fft.fftfreq(N, dx); k0 = 1.4
    V = np.where(abs(x) < .8, 1.35, 0.); p = np.exp(-(x+25)**2/4/5**2+1j*k0*x); p /= np.sqrt((abs(p)**2).sum()*dx); dt = .02; U = np.exp(-.5j*V*dt); W = np.exp(-.5j*q*q*dt)
    f = p.copy()                                        # bó sóng tự do, để tách sóng tới khỏi sóng phản xạ
    fig = plt.figure(figsize=(118*MM, 84*MM)); g = fig.add_gridspec(2, 6, height_ratios=(1, 1.45)); ax = [fig.add_subplot(g[0, 2*i:2*i+2]) for i in range(3)]; d = fig.add_subplot(g[1, :3]); m = fig.add_subplot(g[1, 3:])
    luc = (0, 18, 40); ban = []; n = 0; i = 0; vung = abs(x) < 45
    while n*dt < 40+1e-9:
        if n % 10 == 0: ban.append(abs(p[vung])**2)
        if i < 3 and n*dt >= luc[i]-1e-9:
            a = ax[i]; y = abs(p)**2; a.axvspan(-.8, .8, color=NAU, alpha=.45, lw=0); a.fill_between(x, 0, y, color=XANH, alpha=.25, lw=0); a.plot(x, y, color=XANH, lw=1); a.set(xlim=(-50, 50), ylim=(0, .3)); a.set_xticks([]); a.set_yticks([]); a.set_title(("(a) trước khi đến rào", "(b) đang ở rào", "(c) sau khi gặp rào")[i])
            if i == 1:
                d.axvspan(-.8, .8, color=NAU, alpha=.45, lw=0); d.fill_between(x, 0, y, color=XANH, alpha=.25, lw=0); d.plot(x, y, color=XANH, lw=1.1, label="tới và phản xạ"); d.plot(x[x < -.8], abs(f[x < -.8])**2, color=DO, ls="--", lw=1.1, label="chỉ có sóng tới"); xs, ys = x, y
            if i == 2: P = (y[x > .8]).sum()*dx
            i += 1
        p = U*np.fft.ifft(W*np.fft.fft(U*p)); f = np.fft.ifft(W*np.fft.fft(f)); n += 1
    ax[2].text(-28, .08, f"{so(100*(1-P),0)} %", ha="center"); ax[2].text(30, .05, f"{so(100*P,0)} %", ha="center"); ax[0].set_ylabel(r"$|\Psi|^2$"); print("T", P)
    w = (xs > -9) & (xs < -.8); dinh = [xs[w][j] for j in range(1, w.sum()-1) if ys[w][j-1] < ys[w][j] > ys[w][j+1]]; print("đỉnh", dinh, "lambda/2", pi/k0, "cao nhất", ys.max(), "sóng tới", abs(f).max())
    h_ = .305; d.annotate("", (dinh[-3], h_), (dinh[-2], h_), arrowprops=dict(arrowstyle="<->", color="k", lw=.8, shrinkA=0, shrinkB=0)); d.text((dinh[-3]+dinh[-2])/2, h_+.008, r"$\lambda/2$", ha="center", va="bottom", fontsize=8)
    d.set(xlim=(-16, 4), ylim=(0, .43), xlabel="$x$", ylabel=r"$|\Psi|^2$"); d.set_yticks([]); d.set_xticks([-15, -10, -5, 0]); d.legend(loc="upper left", borderaxespad=0); d.set_title("(d) phóng to hình (b)")
    m.imshow(np.sqrt(np.array(ban)), origin="lower", extent=(-45, 45, 0, 40), aspect="auto", cmap=MOTDAU, interpolation="bilinear"); m.axvline(0, color=NAU, lw=1.6, alpha=.7); m.set(xlabel="$x$", ylabel="$t$"); m.spines[:].set_visible(True); m.set_yticks([0, 18, 40]); m.set_yticklabels(["(a)", "(b)", "(c)"]); m.set_title("(e) toàn bộ quá trình")
    for X_, Y_, s in ((-30, 12, "tới"), (-33, 30, "phản xạ"), (27, 36, "truyền qua")): m.text(X_, Y_, s, ha="center", fontsize=7.5)
    luu(fig, "ch1/figBoSongQuaRao.pdf")

NHAN = """po212 84 8.9542 2.944e-07
po214 84 7.8335 1.6347e-4
po216 84 6.9063 0.144
po218 84 6.1148 185.82
po210 84 5.4075 1.19557e7
rn220 86 6.4048 55.6
rn222 86 5.5904 330177.6
ra224 88 5.7889 313770.24
ra226 88 4.8707 5.0491e10
th228 90 5.5202 6.03526e7
th230 90 4.77 2.379e12
th232 90 4.0816 4.41797e17
u234 92 4.8576 7.747e12
u238 92 4.2698 1.4084e17
pu238 94 5.5932 2.76754e9
pu240 94 5.2558 2.07045e11
cm244 96 5.9016 5.71496e8"""      # AME2020 (Q_alpha) và NUBASE2020 (chu kì bán rã, s)
def gamow(A, Z, Q, r0=1.2):
    Ad = A-4; mu = 3727.379*Ad*931.494/(3727.379+Ad*931.494)*1e6*e/c**2; R = r0*(Ad**(1/3)+4**(1/3))*1e-15; E = Q*1e6*e; b = 2*(Z-2)*ke/E; x = R/b
    G = np.sqrt(2*mu*E)/hbar*b*(np.arccos(np.sqrt(x))-np.sqrt(x*(1-x))); return np.log10(np.log(2)*2*R/np.sqrt(2*E/mu))+2*G/np.log(10), R*1e15, b*1e15
def alpha_ra():
    fig, (a, b) = plt.subplots(1, 2, figsize=(112*MM, 56*MM)); r = np.linspace(9.015, 45, 400); V = 2*82*1.43996/r; Q = 8.954
    rr = np.linspace(9.015, 26.4, 9); w = rr[1]-rr[0]
    for q in rr[:-1]: a.fill_between([q, q+w], Q, 2*82*1.43996/(q+w/2), color=XANHN, edgecolor="w", lw=.6)
    a.plot([0, 9.015, 9.015], [-12, -12, 26.2], color=XANH); a.plot(r, V, color=XANH); a.plot([0, 45], [Q, Q], "--", color=DO, lw=1.1); a.axhline(0, color="k", lw=.5)
    a.text(45, Q+.9, r"8,95 MeV", color=DO, ha="right", fontsize=7.5); a.text(20, 17.5, r"$2(Z-2)e^2/4\pi\epsilon_0r$", ha="left"); a.text(4.5, -11.6, "hạt nhân", ha="center", va="bottom", rotation=90, fontsize=7)
    a.set(xlim=(0, 45), ylim=(-13, 29), xlabel="$r$ (fm)", ylabel="$V$ (MeV)"); a.set_xticks([0, 9, 26.4, 40]); a.set_xticklabels(["0", "$R$", "$b$", "40"]); a.set_title("(a)")
    for i, l in enumerate(NHAN.split("\n")):
        s, Z, E, T = l.split(); A = int("".join(q for q in s if q.isdigit())); E = float(E); Z = int(Z)
        b.plot(E, np.log10(float(T)), "o", color=DO, ms=4, mfc="none", label="Thực nghiệm" if not i else None); b.plot(E, gamow(A, Z, E)[0], "x", color=XANH, ms=4, label="Lí thuyết" if not i else None)
    b.text(8.75, -7.1, "$^{212}$Po", ha="right"); b.text(4.5, 17.6, "$^{232}$Th, $^{238}$U"); b.set(xlim=(3.8, 9.3), ylim=(-8, 20), xlabel=r"$E$ (MeV)", ylabel=r"$\log_{10}(T_{1/2}/\mathrm{s})$"); b.set_yticks([-5, 0, 5, 10, 15]); b.legend(loc="upper right", bbox_to_anchor=(1.03, .84), handletextpad=.1, borderaxespad=0); b.set_title("(b)"); luu(fig, "ch1/figPhanRaAlpha.pdf")

def mat_troi():
    EG, kT = 493.13, 1.3529; E = np.linspace(.01, 16, 800); m = np.exp(-E/kT); g = np.exp(-np.sqrt(EG/E)); p = m*g
    fig, a = plt.subplots(figsize=(RONG*.54, 1.6)); a.plot(E, m, "--", color=DO); a.plot(E, g/g.max()*.95, "-.", color=LUC); a.plot(E, p/p.max()*.8, color=XANH, lw=1.8); a.fill_between(E, 0, p/p.max()*.8, color=XANH, alpha=.15, lw=0)
    a.text(1.75, .5, "số cặp có năng lượng $E$\n" r"$\propto \mathrm{e}^{-E/k_\mathrm{B}T}$", color=DO, va="center", ha="left", fontsize=7.5, bbox=dict(fc="w", ec="none", pad=.5)) if 0 else a.text(1.2, .93, r"$\mathrm{e}^{-E/k_\mathrm{B}T}$", color=DO, ha="left"); a.text(13.2, .93, r"$\mathrm{e}^{-\sqrt{E_\mathrm{G}/E}}$", color=LUC, ha="right"); a.text(6.6, .85, "tích của hai hàm", color=XANH, ha="center")
    a.axvline(6.09, ymax=.75, color=XAM, lw=.7, ls=":"); a.set(xlim=(0, 16), ylim=(0, 1.05), xlabel="$E$ (keV)", ylabel="giá trị tương đối"); a.set_yticks([]); a.set_xticks([0, 1.35, 6.09, 10, 15]); a.set_xticklabels(["0", r"$k_\mathrm{B}T$", "$E_0$", "10", "15"]); luu(fig, "ch1/figMatTroiGamow.pdf")

def dao_dong_co_dien():
    fig, (a, b) = plt.subplots(1, 2, figsize=(82*MM, 22*MM))
    def lx(ax, x0, x1, y, n=8, h_=.12):
        t = np.linspace(0, 1, 2*n+2); y_ = [0]+[h_*(-1)**i for i in range(2*n)]+[0]; ax.plot([x0, x0+.08*(x1-x0)], [y, y], color=XANH, lw=1.1); ax.plot([x1-.08*(x1-x0), x1], [y, y], color=XANH, lw=1.1); ax.plot(x0+(x1-x0)*(.08+.84*t), y+np.array(y_), color=XANH, lw=1.1)
    a.fill_between([-.12, 0], -.35, .65, color=XAM, alpha=.4, lw=0); a.plot([0, 0], [-.35, .65], "k", lw=1); a.plot([0, 3.2], [-.35, -.35], "k", lw=.8); lx(a, 0, 1.75, 0); a.add_patch(plt.Rectangle((1.75, -.34), .62, .68, fc=XANHN, ec=XANH)); a.text(2.06, 0, "$m$", ha="center", va="center"); a.text(.9, .24, "$k$", ha="center")
    a.annotate("", (2.65, .52), (2.06, .52), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1, shrinkA=0, shrinkB=0)); a.text(2.72, .52, "$x$", color=DO, va="center"); a.plot([2.06]*2, [.4, .64], color=DO, lw=.8)
    lx(b, .45, 2.35, 0); 
    for x, r, m, s in ((.25, .22, DO, "$m_1$"), (2.7, .36, XANH, "$m_2$")): b.add_patch(plt.Circle((x, 0), r, fc=m, ec="none", alpha=.85)); b.text(x, -.62, s, ha="center")
    b.text(1.4, .24, "$k$", ha="center")
    for q, s in ((a, "(a)"), (b, "(b)")): q.set_aspect("equal"); q.axis("off"); q.set_title(s); q.set(xlim=(-.15, 3.25), ylim=(-.82, .74))
    luu(fig, "ch1/figOscClassic.pdf")

def ban_thu():
    fig, ax = plt.subplots(1, 2, figsize=(97*MM, 45*MM), sharey=True)
    for a, chan, bo in ((ax[0], True, ((.49, XAM, ":"), (.5, XANH, "-"), (.51, DO, "--"))), (ax[1], False, ((1.47, XAM, ":"), (1.5, XANH, "-"), (1.53, DO, "--")))):
        for E, m, l in bo:
            s = solve_ivp(lambda x, y: [y[1], (x*x-2*E)*y[0]], (0, 5), [1, 0] if chan else [0, 1.5], rtol=1e-11, atol=1e-13, dense_output=True); x = np.linspace(0, 5, 500); y = s.sol(x)[0]
            if E in (.5, 1.5): y = np.exp(-x*x/2)*(1 if chan else 1.5*x)
            y = np.where(abs(y) > 2.2, np.nan, y); X = np.r_[-x[::-1], x]; Y = np.r_[(1 if chan else -1)*y[::-1], y]; a.plot(X, Y, color=m, ls=l, lw=1.7 if m == XANH else 1.1, label=so(E, 2)+r"$\,\hbar\omega$")
        a.axhline(0, color="k", lw=.5); a.set(xlim=(-4.6, 4.6), ylim=(-1.75, 1.95), xlabel=r"$\sqrt{\alpha}\,x$"); a.set_yticks([]); a.set_xticks([-4, -2, 0, 2, 4]); a.legend(loc="upper center", ncol=3, handlelength=1.5, columnspacing=.7, handletextpad=.3, bbox_to_anchor=(.5, 1.18), fontsize=7.2)
    ax[0].set_ylabel(r"$\psi$"); luu(fig, "ch1/figBanThu.pdf")

def dao_dong_ham():
    fig, ax = plt.subplots(1, 2, figsize=(RONG, 2.15)); x = np.linspace(-4.6, 4.6, 700)      # góp ý 31/12: trục toạ độ rộng gấp 1,5 lần
    for a, bp in zip(ax, (0, 1)):
        a.plot(x, x*x/2, color="k", lw=.9)
        for v in range(5):
            y = hermite(v)(x)*np.exp(-x*x/2)/np.sqrt(2.**v*factorial(v)*np.sqrt(pi)); y = y*.62 if not bp else y*y*1.35; m = DO if bp else XANH; a.plot(x, v+.5+y, color=m, lw=1.2); a.fill_between(x, v+.5, v+.5+y, color=m, alpha=.14, lw=0); a.plot([-4.6, 4.6], [v+.5]*2, color=XAM, lw=.4); a.text(4.9, v+.5, f"$v={v}$", va="center", fontsize=7.5)
        a.set(xlim=(-4.6, 5.6), ylim=(0, 5.6), xlabel=r"$\sqrt{\alpha}\,x$"); a.set_xticks([-4, -2, 0, 2, 4]); a.set_title((r"(a) $\psi_v$", r"(b) $|\psi_v|^2$")[bp]); a.set_yticks([.5, 1.5, 2.5, 3.5, 4.5]); a.set_yticklabels(["1/2", "3/2", "5/2", "7/2", "9/2"] if not bp else [])
    ax[0].set_ylabel(r"$E/\hbar\omega$"); luu(fig, "ch1/figOscEPsi.pdf")

def mat_3d(fig, o, n, m, Lx=1, zoom=1.22):
    """Mặt ψ(x, y) có các đường đẳng mức nằm trên mặt. o: khung [trái, dưới, rộng, cao]."""
    x = np.linspace(0, Lx, 121*Lx); y = np.linspace(0, 1, 121); X, Y = np.meshgrid(x, y); z = np.sin(n*pi*X/Lx)*np.sin(m*pi*Y)
    a = fig.add_axes(o, projection="3d", computed_zorder=False); a.set_axis_off(); a.patch.set_visible(False)
    a.plot([0, Lx, Lx, 0, 0], [0, 0, 1, 1, 0], [0]*5, color="k", lw=.8, zorder=1)
    a.plot_surface(X, Y, z, cmap=HAIDAU, vmin=-1.15, vmax=1.15, rcount=60, ccount=60*Lx, shade=False, lw=0, antialiased=False, rasterized=True, zorder=2)
    # đường đẳng mức trên mặt, bỏ các đoạn bị phần khác của mặt che khuất
    e_, z_ = np.deg2rad(30), np.deg2rad(-58); d = np.array([np.cos(e_)*np.cos(z_), np.cos(e_)*np.sin(z_), np.sin(e_)/.31]); u = np.linspace(.02, 1.4, 160)[:, None]
    q = plt.figure(); cs = q.gca().contour(X, Y, z, levels=MUC); plt.close(q)
    for c_, ds in zip(MUC, cs.allsegs):
        for g in ds:
            px, py = g[:, 0]+u*d[0], g[:, 1]+u*d[1]; pz = c_+u*d[2]; trong = (px > 0) & (px < Lx) & (py > 0) & (py < 1)
            che = (trong & (np.sin(n*pi*px/Lx)*np.sin(m*pi*py) > pz+.015)).any(0); a.plot(np.where(che, np.nan, g[:, 0]), np.where(che, np.nan, g[:, 1]), c_, color="k", lw=.45, zorder=3)
    a.set(xlim=(0, Lx), ylim=(0, 1), zlim=(-1, 1)); a.set_box_aspect((Lx, 1, .62), zoom=zoom); a.view_init(30, -58)
    for q in a.collections+a.lines: q.set_clip_on(False)
    a.plot([0, Lx], [0, 0], [0, 0], color="k", lw=.8, zorder=5, clip_on=False); a.plot([Lx, Lx], [0, 1], [0, 0], color="k", lw=.8, zorder=5, clip_on=False)
    a.text(.5*Lx, -.24, 0, "$x$", fontsize=7.5, ha="center", va="center"); a.text(Lx+.17, .5, 0, "$y$", fontsize=7.5, ha="center", va="center")
def ban_do(fig, o, n, m, Lx=1):
    """Bản đồ của ψ(x, y) nhìn từ trên xuống, có các đường đẳng mức."""
    x = np.linspace(0, Lx, 121*Lx); y = np.linspace(0, 1, 121); X, Y = np.meshgrid(x, y); z = np.sin(n*pi*X/Lx)*np.sin(m*pi*Y)
    b = fig.add_axes(o); b.imshow(z, origin="lower", extent=(0, Lx, 0, 1), cmap=HAIDAU, vmin=-1.15, vmax=1.15); b.set_xticks([]); b.set_yticks([]); b.spines[:].set_visible(True)
    b.contour(X, Y, z, levels=MUC, colors="k", linewidths=.45, linestyles="solid")
    for r in range(n):
        for c_ in range(m): b.text((r+.5)*Lx/n, (c_+.5)/m, "+" if (r+c_) % 2 == 0 else "−", ha="center", va="center", color="w", fontsize=9)
    b.set_xlabel("$x$", labelpad=1); b.set_ylabel("$y$", rotation=0, labelpad=4, va="center")
MUC = [-.8, -.6, -.4, -.2, .2, .4, .6, .8]

def ho_2d():
    # Cùng thang màu và cùng kiểu với hình suy_bien: xanh là dương, đỏ là âm.
    fig = plt.figure(figsize=(100*MM, 66*MM), layout="none")
    for i, (n, m) in enumerate(((1, 1), (2, 1), (2, 2))):
        mat_3d(fig, [.03+i*.32, .5, .32, .46], n, m); ban_do(fig, [.03+i*.32+.045, .06, .235, .356], n, m)
        fig.text(.03+(i+.5)*.32, .955, rf"$\psi_{{{n},{m}}}$", ha="center", va="center", fontsize=8.5)
    luu(fig, "ch1/fig2DWaveFunc.pdf")

def suy_bien():
    W, H = 120, 48; fig = plt.figure(figsize=(W*MM, H*MM), layout="none"); x0 = 6.
    for n, m, Lx, s in ((2, 1, 1, "(a)"), (1, 2, 1, "(b)"), (4, 1, 2, "(c)"), (2, 2, 2, "(d)")):
        w = 16.5*Lx; mat_3d(fig, [(x0-3)/W, 18/H, (w+6)/W, 30/H], n, m, Lx, zoom=1.08 if Lx == 1 else 1.18); ban_do(fig, [x0/W, 5/H, w/W, 16.5/H], n, m, Lx)
        fig.text((x0+w/2)/W, 45/H, rf"{s} $\psi_{{{n},{m}}}$", ha="center", va="center", fontsize=8.5); x0 += w+(4.6 if Lx == 1 else 5.)
    luu(fig, "ch1/fig2DDegen.pdf")

def retinal():
    """Retinal đổi hình dạng: mạch 11-cis bị gập, mạch toàn trans duỗi thẳng, và mô hình hố thế của 12 điện tử pi."""
    W, H, u0 = 102, 56, 3.8; fig = plt.figure(figsize=(W*MM, H*MM), layout="none"); q = np.pi/6   # u0: độ dài một liên kết trên giấy, mm
    P = {6: np.array([0., 0.])}                                          # C6 ... C15, N: mạch gấp khúc toàn trans, độ dài liên kết bằng 1
    for k in range(7, 17): P[k] = P[k-1]+np.array([np.cos(q), np.sin(q)*(-1 if k % 2 else 1)])
    nhanh = {9: np.array([0, -1.]) if P[9][1] < P[8][1] else np.array([0, 1.]), 13: None}; nhanh[13] = nhanh[9]
    def gap(v):                                                          # quay 180 độ quanh liên kết 11-12 = phép đối xứng qua đường thẳng 11-12
        o, d = P[11], P[12]-P[11]; d = d/np.hypot(*d); r = v-o; return o+2*d*(r@d)-r
    def ve(a, cis):
        Q = {k: (gap(v) if cis and k > 12 else v) for k, v in P.items()}; nh = {9: P[9]+nhanh[9], 13: P[13]+nhanh[13]}; nh = {k: (gap(v) if cis and k > 12 else v) for k, v in nh.items()}
        # vòng sáu cạnh của beta-ionone, C6 là một đỉnh, C5=C6 là liên kết đôi; hướng ra xa mạch
        tam = Q[6]+np.array([-np.cos(q), .5])
        R = [tam+np.array([np.cos(b), np.sin(b)]) for b in np.deg2rad(np.arange(-30, 330, 60))]
        net = lambda u, v, **k: a.plot([u[0], v[0]], [u[1], v[1]], solid_capstyle="round", **{**dict(color=XANH, lw=1.2), **k})
        def doi(u, v, dau=1, **k):
            d = v-u; d = d/np.hypot(*d); p = np.array([-d[1], d[0]])*.22*dau; net(u, v, **k); net(u+p+d*.13, v+p-d*.13, **{**dict(lw=.95), **k})
        for i in range(6): (doi if i == 5 else net)(R[i], R[(i+1) % 6])
        net(R[5], R[5]+np.array([0, -1.]))                                 # nhóm CH3 ở C5, rồi hai nhóm CH3 ở C1
        for b in (75, 5): net(R[1], R[1]+.95*np.array([np.cos(np.deg2rad(b)), np.sin(np.deg2rad(b))]))
        for k in range(6, 16):
            if k == 11: doi(Q[11], Q[12], color=DO, lw=1.6)
            elif k % 2: doi(Q[k], Q[k+1])
            else: net(Q[k], Q[k+1])
        for k in (9, 13): net(Q[k], nh[k])
        for k in (11, 12):
            g = (Q[k]-(Q[k-1]+Q[k+1])/2); g = g/np.hypot(*g); a.text(*(Q[k]+g*.66), str(k), ha="center", va="center", fontsize=7.5, color=DO)
        d = Q[16]-Q[15]; e_ = (Q[14]-Q[15]); a.text(*(Q[16]), "N", ha="center", va="center", fontsize=8, bbox=dict(fc="w", ec="none", pad=.8)); w = Q[16]+(Q[15]-Q[14])*1.; net(Q[16]+(w-Q[16])*.45, w); a.text(*(w+(w-Q[16])*.65), "Pr", ha="center", va="center", fontsize=8, bbox=dict(boxstyle="round,pad=.28", fc=XANHN, ec="none"))
        a.set_aspect("equal"); a.set_axis_off(); return Q
    A = fig.add_axes([.02, .425, 14.6*u0/W, 7.5*u0/H]); B = fig.add_axes([.02, .01, 14.6*u0/W, 4.4*u0/H]); ve(A, True); ve(B, False)
    for a in (A, B): a.set_xlim(-2.6, 12.0)
    A.set_ylim(-2.1, 5.4); B.set_ylim(-2.1, 2.3)
    fig.text(.02, .95, "(a) 11-cis, trong bóng tối", fontsize=8.5, va="center"); fig.text(.02, .39, "(b) toàn trans, sau khi hấp thụ photon", fontsize=8.5, va="center")
    g = fig.add_axes([.71, .1, .27, .8]); g.set_title("(c)", fontsize=8.5, pad=4)
    g.plot([0, 0, 1, 1], [70, 0, 0, 70], color=XANH, lw=1.4)
    for n in range(1, 9):
        g.plot([.04, .96], [n*n]*2, color=XANH if n < 7 else XAM, lw=.9)
        if n > 2 or n == 1: g.text(1.05, n*n, f"$n={n}$" if n in (6, 7) else f"{n}", va="center", fontsize=7.5)
        if n < 7:
            g.plot((.36, .52), [n*n]*2, "o", color=XANH, ms=3.4)
    g.annotate("", (.8, 49), (.8, 36), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.3, mutation_scale=8, shrinkA=0, shrinkB=0)); u = np.linspace(0, 1, 200)
    g.text(.74, 42.5, r"$h\nu$", color=DO, ha="right", va="center", fontsize=8)
    g.set(xlim=(-.05, 1.35), ylim=(-3, 72)); g.set_axis_off(); g.annotate("", (0, -3.2), (1, -3.2), arrowprops=dict(arrowstyle="<|-|>", color="k", lw=.7, mutation_scale=6, shrinkA=0, shrinkB=0), annotation_clip=False); g.text(.5, -5.2, "$L$", ha="center", va="top", fontsize=8)
    luu(fig, "ch1/figRetinal.pdf")

def cham_luong_tu():
    br = lambda D: 1.74+hbar**2*pi**2/2/(D/2*1e-9)**2*(1/.13+1/.45)/m_e/e-1.786*ke/(10.6*D/2*1e-9)/e
    fig, a = plt.subplots(figsize=(75*MM, 48*MM)); D = np.linspace(2.8, 9, 300); ho = np.array([br(q) for q in D]); a.plot(D, ho, color=XANH)
    for lo, hi, m, s in ((2.48, 2.85, "#CFE3F5", "xanh lam"), (2.17, 2.48, "#D3EBD3", "xanh lục"), (2.0, 2.17, "#F7EFC0", "vàng, cam"), (1.75, 2.0, "#F4CFC8", "đỏ")): a.axhspan(lo, hi, color=m, lw=0); a.text(8.9 if hi > 2.2 else 2.9, (lo+hi)/2, s, ha="right" if hi > 2.2 else "left", va="center", fontsize=7.5)
    a.axhline(1.74, color=XAM, ls="--", lw=.8); a.text(3.0, 1.68, "tinh thể lớn, 1,74 eV", va="top", fontsize=7.5)
    for q in (4.6, 7.1): a.plot(q, br(q), "o", color=DO, ms=4); a.annotate(so(q, 1)+" nm", (q, br(q)), (q+.25, br(q)+.13), fontsize=7.5)
    a.set(xlim=(2.8, 9), ylim=(1.5, 2.95), xlabel="đường kính (nm)", ylabel="năng lượng photon (eV)"); a.set_yticks([1.5, 2, 2.5]); a.set_yticklabels(["1,5", "2,0", "2,5"]); luu(fig, "ch1/figChamLuongTu.pdf")

def rao_nghieng():
    fig, ax = plt.subplots(1, 3, figsize=(100*MM, 46*MM), sharey=True); x = np.linspace(-1.1, 1.6, 1200); Ip = 15.76; TIM = "#7A3FA0"
    V0 = lambda x: -1.44/np.sqrt(x*x+.052**2); Kmax = 3.17*5.98       # động năng lớn nhất khi trở về, eV
    for a, F, s in zip(ax, (0, 27.4, -27.4), ("(a) không có laser", "(b) có laser", "(c) nửa chu kì sau")):
        V = V0(x)-F*x; a.plot(x, V, color=XANH); a.plot((-.09, .09), [-Ip]*2, color=DO)
        if a is ax[1]:
            m = (x > .05) & (V > -Ip); a.fill_between(x[m], -Ip, V[m], color=XANHN, lw=0); xe = x[m][-1]; a.annotate("", (xe+.32, -Ip), (.1, -Ip), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.1, ls="--", shrinkA=0, shrinkB=0)); print("be day rao, nm:", xe-x[m][0])
        if a is ax[2]:
            xq = brentq(lambda u: V0(u)+27.4*u-Kmax, .3, 1.2); print("diem quay, nm:", xq, "h nu, eV:", Kmax+Ip)
            a.annotate("", (.03, Kmax), (xq, Kmax), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.1, shrinkA=0, shrinkB=0)); a.annotate("", (0, -Ip), (0, Kmax), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1, ls=":", shrinkA=0, shrinkB=0))
            u = np.linspace(0, 1, 200); a.plot(-.12-.6*u, 3+1.6*np.sin(2*pi*5*u), color=TIM, lw=1); a.annotate("", (-.98, 3), (-.72, 3), arrowprops=dict(arrowstyle="-|>", color=TIM, lw=1, shrinkA=0, shrinkB=0)); a.text(-.55, 6.5, r"$h\nu$", color=TIM, ha="center")
        a.set(xlim=(-1.1, 1.3), ylim=(-32, 25)); a.set_xticks([-1, 0, 1]); a.set_title(s, fontsize=8); a.set_xlabel("$x$ (nm)")
    ax[0].text(.14, -Ip, "$-I_\\mathrm{p}$", color=DO, va="center"); ax[0].set_yticks([-20, 0, 20]); ax[0].set_ylabel("$V$ (eV)"); luu(fig, "ch1/figRaoNghieng.pdf")

T = (ho_the, loai_nghiem, song_dung_t, muc_nang_luong, ham_song_ho, truc_giao, lac, ho_huu_han, rao_the, bo_song_rao, alpha_ra, mat_troi, dao_dong_co_dien, ban_thu, dao_dong_ham, ho_2d, suy_bien, retinal, cham_luong_tu, rao_nghieng)
if __name__ == "__main__":
    for f in T:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
