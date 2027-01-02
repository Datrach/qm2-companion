"""Hình của chương 4 vẽ mới hoặc vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
from figure_style import *; import figure_style
from pathlib import Path
figure_style.RA=figure_style.RA/"ch1"
import ch04_schrodinger as C4
from ch04_schrodinger import *
from matplotlib.patches import Circle
mui=lambda c="k",lw=.9,**k: dict(arrowstyle="-|>",color=c,lw=lw,shrinkA=0,shrinkB=0,mutation_scale=8,**k)

def muc_nang_luong():
    fig, ax = plt.subplots(1, 3, figsize=(104*MM, 42*MM), width_ratios=(1, 1, 1.25)); a, b, d = ax
    a.plot([0, 0, 1, 1], [27, 0, 0, 27], color=XANH)
    for n in range(1, 6): a.plot([0, 1], [n*n]*2, color=DO, lw=1); a.text(1.08, n*n, f"$n={n}$", va="center", fontsize=7.5)
    a.set(xlim=(-.1, 1.6), ylim=(-1, 28)); a.set_title(r"(a) $E_n\propto n^2$")
    x = np.linspace(-1, 1, 200); b.plot(x, 6.3*x*x, color=XANH)
    for v in range(6): w = np.sqrt((v+.5)/6.3); b.plot([-w, w], [v+.5]*2, color=DO, lw=1); b.text(1.1, v+.5, f"$v={v}$", va="center", fontsize=7.5)
    b.set(xlim=(-1.1, 1.75), ylim=(-.25, 6.5)); b.set_title(r"(b) $E_v\propto v+1/2$")
    r = np.linspace(1.2, 23, 900)
    for q in (1, -1): d.plot(q*r, -1/r, color=XANH)
    for n in (1, 2, 3): d.plot([-2*n*n, 2*n*n], [-.5/n**2]*2, color=DO, lw=1)
    for n, y in ((1, -.5), (2, -.16), (3, -.075)): d.text(25.5, y, f"$n={n}$", va="center", fontsize=7.5)
    d.plot([2.6, 24.5], [-.5]*2, color=XAM, lw=.5); d.plot([8.6, 24.5], [-.125, -.155], color=XAM, lw=.5); d.plot([18.3, 24.5], [-.0556, -.072], color=XAM, lw=.5)
    d.plot([-23.5, 24.5], [0, 0], color="k", lw=.7, ls="--"); d.text(25.5, .015, "$E=0$", va="center", fontsize=7.5)
    d.set(xlim=(-23.5, 41), ylim=(-.78, .09)); d.set_title(r"(c) $E_n\propto -1/n^2$")
    for q in ax: q.set_xticks([]); q.set_yticks([]); q.spines[:].set_visible(False)
    a.spines["left"].set_visible(True); a.set_ylabel("$E$"); luu(fig, "figEnergyInWells.pdf")

def truc_giao():
    fig, ax = plt.subplots(1, 3, figsize=(104*MM, 29*MM), sharey=True); x = np.linspace(0, 1, 500)
    for a, (i, j) in zip(ax, ((2, 2), (1, 2), (2, 4))):
        y = 2*np.sin(i*pi*x)*np.sin(j*pi*x); a.axhline(0, color="k", lw=.6); a.plot(x, y, color="k", lw=.9)
        a.fill_between(x, 0, np.where(y > 0, y, 0), color=XANH, alpha=.4, lw=0); a.fill_between(x, 0, np.where(y < 0, y, 0), color=DO, alpha=.4, lw=0, hatch="////", edgecolor=DO)
        a.set_title(rf"$\psi_{i}\psi_{j}$, diện tích bằng {1 if i == j else 0}", fontsize=7.8); a.set_xticks([0, 1]); a.set_xticklabels(["0", "$L$"]); a.set_yticks([]); a.set(xlim=(0, 1), ylim=(-1.85, 2.15))
    luu(fig, "figQwellOrthnormal.pdf")

def ho_huu_han():
    A2 = 20; A = np.sqrt(A2); fig, (a, b) = plt.subplots(1, 2, figsize=(100*MM, 49*MM)); z = np.linspace(.001, A, 3000)
    t1 = z*np.tan(z); t2 = -z/np.tan(z); t1[(t1 < 0)] = np.nan; t2[(t2 < 0)] = np.nan
    a.plot(z, t1, color=XANH); a.plot(z, t2, color=LUC, ls="--"); a.plot(z, np.sqrt(A2-z*z), color=DO, ls="-.")
    f = (lambda q: q*np.tan(q)-np.sqrt(A2-q*q), lambda q: -q/np.tan(q)-np.sqrt(A2-q*q))
    xi = [brentq(f[0], .1, 1.5), brentq(f[1], 1.6, 3.1), brentq(f[0], 3.2, 4.4)]; print(xi)
    for i, q in enumerate(xi): a.plot(q, np.sqrt(A2-q*q), "o", color="k", ms=4); a.text((1.5, 2.85, 4.05)[i], np.sqrt(A2-q*q)+(.42, .42, .36)[i], rf"$\xi_{i+1}$", ha="left", va="center")
    a.set(xlim=(0, 6.2), ylim=(0, 7), xlabel=r"$\xi$"); a.set_title("(a)", x=-.05); a.set_xticks(range(6)); a.text(1.25, 7.2, r"$\xi\tan\xi$", ha="center", fontsize=7.5, color=XANH); a.text(2.95, 7.2, r"$-\xi\cot\xi$", ha="center", fontsize=7.5, color=LUC); a.text(4.62, 1.0, r"$\sqrt{A^2-\xi^2}$", fontsize=7.5, color=DO)
    x = np.linspace(-2, 2, 800); b.plot([-2, -1, -1, 1, 1, 2], [A2, A2, 0, 0, A2, A2], color="k", lw=1)
    b.axvspan(-2, -1, color=XANHN, alpha=.45, lw=0); b.axvspan(1, 2, color=XANHN, alpha=.45, lw=0)
    for i, q in enumerate(xi):
        g = np.cos if i != 1 else np.sin; K = np.sqrt(A2-q*q); y = np.where(abs(x) < 1, g(q*x), g(q)*np.exp(-K*(abs(x)-1))*(1 if i != 1 else np.sign(x)))
        b.plot([-1, 1], [q*q]*2, color=XAM, lw=.5, ls=":"); b.plot(x, q*q+2.3*y, color=(XANH, LUC, DO)[i], ls=("-", "--", "-.")[i]); b.text(2.08, q*q, f"$E_{i+1}$", va="center", fontsize=8)
    b.set(xlim=(-2, 2), ylim=(-2, 22.5), ylabel="năng lượng"); b.yaxis.labelpad = -3; b.set_xticks([-1, 0, 1]); b.set_xticklabels(["$-L$", "0", "$L$"]); b.set_yticks([0, A2]); b.set_yticklabels(["0", "$V_0$"]); b.set_title("(b)"); luu(fig, "figFiniteWellTan.pdf")

def rao_the():
    fig, (a, b) = plt.subplots(1, 2, figsize=(106*MM, 48*MM)); ep = np.linspace(.001, 4, 3001)
    for v, m, l in ((1, XAM, ":"), (10, XANH, "-"), (100, DO, "--")):
        q = np.sqrt(v*(ep-1)+0j); s = (np.sin(q)**2).real; T = 1/(1+s/(4*ep*(ep-1)+1e-15)); a.plot(ep, T, color=m, ls=l, lw=1.1, label=f"$v={v}$")
    a.axvline(1, color="k", lw=.5); a.set(xlim=(0, 4), ylim=(0, 1.05), xlabel="ϵ$\\,=E/V_0$", ylabel="$T$"); a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "0,5", "1"]); a.legend(loc="lower right"); a.set_title("(a)")
    k1, V0 = 5., 45.; kp = np.sqrt(V0-k1**2+0j).real; L = .45; ex = np.exp
    M = np.array([[-1, 1, 1, 0], [1j*k1, kp, -kp, 0], [0, ex(kp*L), ex(-kp*L), -ex(1j*k1*L)], [0, kp*ex(kp*L), -kp*ex(-kp*L), -1j*k1*ex(1j*k1*L)]]); r, cc, dd, t = np.linalg.solve(M, [1, 1j*k1, 0, 0])
    x = np.linspace(-2.6, 3.0, 1600); y = np.where(x < 0, ex(1j*k1*x)+r*ex(-1j*k1*x), np.where(x < L, cc*ex(kp*x)+dd*ex(-kp*x), t*ex(1j*k1*x))).real*1.0
    b.fill_between([0, L], -2, 2.6, color=XANHN, lw=0); b.plot(x[x <= 0], y[x <= 0], color=XANH); b.plot(x[(x >= 0) & (x <= L)], y[(x >= 0) & (x <= L)], color=DO); b.plot(x[x >= L], y[x >= L], color=XANH); b.axhline(0, color="k", lw=.5)
    b.text(-1.3, 2.25, "sóng tới và\nsóng phản xạ", ha="center", va="center", fontsize=7.5); b.text(1.75, 1.05, "sóng\ntruyền qua", ha="center", va="center", fontsize=7.5); b.set(xlim=(-2.6, 3.0), ylim=(-2, 2.8), ylabel=r"$\mathrm{Re}\,\psi$"); b.set_xticks([0, L]); b.set_xticklabels(["0", "$L$"]); b.set_yticks([]); b.set_title("(b)"); luu(fig, "fig1DWellTrans.pdf")

def alpha_ra():
    fig, (a, b) = plt.subplots(1, 2, figsize=(118*MM, 54*MM), gridspec_kw=dict(wspace=.1)); r = np.linspace(9.015, 45, 400); V = 2*82*1.43996/r; Q = 8.954
    rr = np.linspace(9.015, 26.4, 9); w = rr[1]-rr[0]
    for q in rr[:-1]: a.fill_between([q, q+w], Q, 2*82*1.43996/(q+w/2), color=XANHN, edgecolor="w", lw=.6)
    a.plot([0, 9.015, 9.015], [-12, -12, 26.2], color=XANH); a.plot(r, V, color=XANH); a.plot([0, 45], [Q, Q], "--", color=DO, lw=1.1); a.axhline(0, color="k", lw=.5)
    a.text(45, Q+.9, r"8,95 MeV", color=DO, ha="right", fontsize=7.5); a.text(19.5, 17.5, "$2(Z-2)\\mathrm{e}^2/4\\pi$ϵ$_0r$", ha="left"); a.text(10.4, -8.6, "hạt nhân", ha="left", va="center", fontsize=7.5); a.annotate("", (5.5, -8.6), (10.1, -8.6), arrowprops=mui(lw=.7))
    a.set(xlim=(0, 45), ylim=(-13, 29), xlabel="$r$ (fm)", ylabel="$V$ (MeV)"); a.set_xticks([0, 9, 26.4, 40]); a.set_xticklabels(["0", "$R$", "$b$", "40"]); a.set_title("(a)")
    for i, l in enumerate(C4.NHAN.split("\n")):
        s, Z, E, T = l.split(); A = int("".join(q for q in s if q.isdigit())); E = float(E); Z = int(Z)
        b.plot(E, np.log10(float(T)), "o", color=DO, ms=4, mfc="none", label="thực nghiệm" if not i else None); b.plot(E, gamow(A, Z, E)[0], "x", color=XANH, ms=4, label="lí thuyết" if not i else None)
    b.text(8.75, -7.1, "$^{212}$Po", ha="right"); b.text(4.5, 17.6, "$^{232}$Th, $^{238}$U"); b.set(xlim=(3.8, 9.3), ylim=(-8, 20), xlabel=r"$E$ (MeV)", ylabel=r"$\log_{10}(T_{1/2}/\mathrm{s})$"); b.set_yticks([-5, 0, 5, 10, 15]); b.legend(loc="upper right", bbox_to_anchor=(1.03, .84), handletextpad=.1, borderaxespad=0); b.set_title("(b)"); luu(fig, "figPhanRaAlpha.pdf")

def ho_2d():
    W, H = 120, 36; fig = plt.figure(figsize=(W*MM, H*MM), layout="none")
    for i, (n, m) in enumerate(((1, 1), (2, 2))):
        x0 = 1+i*61; mat_3d(fig, [(x0-1)/W, 2/H, 32/W, 30/H], n, m); ban_do(fig, [(x0+36)/W, 5/H, 22/W, 22/H], n, m)
        fig.text((x0+29)/W, 33.5/H, rf"({'ab'[i]}) $\psi_{{{n},{m}}}$", ha="center", va="center", fontsize=8.5)
    luu(fig, "fig2DWaveFunc.pdf")

def stm():
    W, H = 118, 52; fig = plt.figure(figsize=(W*MM, H*MM), layout="none")
    a = fig.add_axes([1/W, 1/H, 46/W, 45/H]); a.set_axis_off(); a.set(xlim=(0, 46), ylim=(-1.5, 43.5)); R = 3.1
    def ng(x, y, c): a.add_patch(Circle((x, y), R, fc=c, ec="k", lw=.6, zorder=3))
    for i in range(7): ng(3.4+2*R*i, 7.6, XANHN)
    for i in range(6): ng(3.4+R+2*R*i, 7.6-1.732*R+.0, XANHN)
    x0 = 3.4+2*R*3; h = 1.732*R; y0 = 20.5
    for k, c in ((0, 1), (1, 2), (2, 3), (3, 4)):
        for j in range(c): ng(x0+(2*j-c+1)*R, y0+k*h, DON)
    yt, yd = 7.6+R, y0-R
    a.annotate("", (x0, yd-.1), (x0, yt+.1), arrowprops=mui(DO, 2.6))
    for s in (-1, 1): a.annotate("", (x0+s*(R+.4), y0+h-R-.1), (x0+s*(R+1.6), yt+.1), arrowprops=mui(DO, .6))
    xd = x0+15; a.plot([x0+.5*R, xd+1.5], [yd, yd], color="k", lw=.5); a.annotate("", (xd, yd), (xd, yt), arrowprops=dict(arrowstyle="<|-|>", color="k", lw=.7, shrinkA=0, shrinkB=0, mutation_scale=7)); a.text(xd+1.2, (yd+yt)/2, "$d$", va="center")
    a.text(x0-9.5, y0+1.2*h, "mũi nhọn", ha="right", va="center", fontsize=7.5); a.text(x0-14.5, (yd+yt)/2, "khe\nchân không", ha="center", va="center", fontsize=7.5); 
    fig.text(23/W, 48.5/H, "(a)", ha="center", va="center", fontsize=8.5)
    b = fig.add_axes([56/W, 7/H, 61/W, 38/H]); d = .5; Ph = 4.5; eV = .8      # z (nm), năng lượng (eV), mẫu ở trái, mũi nhọn ở phải
    zL, zR = -.42, d+.42; b.fill_between([zL, 0], -3.2, 0, color=XANHN, lw=0); b.fill_between([d, zR], -3.2, -eV, color=DON, lw=0)
    b.plot([zL, 0, 0], [0, 0, Ph], color=XANH); b.plot([0, d], [Ph, Ph-eV], color=XANH); b.plot([d, d, zR], [Ph-eV, -eV, -eV], color=XANH)
    z = np.linspace(zL, 0, 400); ka = 10.87; k = 22.; A = .95; ph = np.arctan(-ka/k); nn = np.cos(-ph)   # cos(kz+ph) khớp hàm và đạo hàm với e^{-ka z}
    y = lambda q: A*np.cos(k*q-ph-2*0)/np.cos(ph); u = np.where(z <= 0, A*(np.cos(k*z)-ka/k*np.sin(k*z)), 0); b.plot(z, u*.9, color=DO, lw=1.1)
    zz = np.linspace(0, d, 200); b.plot(zz, .9*A*np.exp(-5.2*zz), color=DO, lw=1.1); print("hệ số vẽ, không theo tỉ lệ")
    a0 = .9*A*np.exp(-5.2*d); z3 = np.linspace(d, zR, 200); b.plot(z3, a0*np.cos(k*(z3-d)), color=DO, lw=1.1)
    b.annotate("", (.1, Ph-.2), (.1, 0), arrowprops=dict(arrowstyle="<|-|>", color="k", lw=.7, shrinkA=0, shrinkB=0, mutation_scale=7)); b.text(.13, 2.6, "4,5 eV", va="center", fontsize=7.5)
    b.plot([d, zR+.02], [0, 0], color="k", lw=.5, ls="--"); 
    b.annotate("", (zR-.1, 0), (zR-.1, 1.1), arrowprops=mui(lw=.7)); b.annotate("", (zR-.1, -eV), (zR-.1, -eV-1.1), arrowprops=mui(lw=.7)); b.text(zR-.13, -eV-.62, "e$V$", ha="right", va="center")
    b.text(zL/2, -2.4, "mẫu", ha="center", va="center", fontsize=7.5); b.text(d+.21, -2.6, "mũi nhọn", ha="center", va="center", fontsize=7.5); b.text(d/2, -2.4, "chân không", ha="center", va="center", fontsize=7.5)
    b.set(xlim=(zL, zR+.03), ylim=(-3.2, 5.1), ylabel="năng lượng"); b.set_yticks([]); b.set_xticks([0, d]); b.set_xticklabels(["0", "$d$"]); b.set_xlabel("$z$", labelpad=-4)
    fig.text(86/W, 48.5/H, "(b)", ha="center", va="center", fontsize=8.5); luu(fig, "figSTM.pdf")
T4=(muc_nang_luong, truc_giao, ho_huu_han, rao_the, alpha_ra, ho_2d, stm)
if __name__=="__main__":
    for f in T4: f()
