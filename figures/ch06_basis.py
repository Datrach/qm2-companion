"""Hình chương 6. Chạy: python3 ch06_basis.py [tên hình ...]"""
import sys
from figure_style import *
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Wedge, Polygon, Arc

def cat(f, ten):
    """Lưu và cắt lề trắng, để cỡ in đúng bằng phần có nét vẽ."""
    luu(f, ten, bbox_inches="tight", pad_inches=.02)

def figWfProp():
    f, a = plt.subplots(1, 4, figsize=(NHO*RONG+.35, 1.05))
    x = np.linspace(-3, 3, 400)
    t = np.linspace(-1.5, 1.5, 300)
    a[0].plot(1.1*t**3-1.7*t, t*1.2+2, color=XANH); a[0].axvline(0, .08, .9, color=XAM, lw=.8, ls=":")
    for r in (-1, 0, 1): a[0].plot(0, 2+1.2*r*np.sqrt(1.7/1.1), "o", color=DO, ms=3.2)
    a[1].plot(x[x < 0], 1+.7*np.sin(x[x < 0]*1.6+1)+.8, color=XANH); a[1].plot(x[x >= 0], 1.1+.6*np.cos(x[x >= 0]*1.5), color=XANH)
    a[1].plot(0, 1.8+.7*np.sin(1), "o", color=DO, ms=3.2); a[1].plot(0, 1.7, "o", mfc="w", mec=DO, ms=3.4)
    y = .35/np.abs(x); y[y > 3.8] = np.nan
    a[2].plot(x, y+.15, color=XANH); a[2].axvline(0, .02, .98, color=DO, lw=.9, ls="--")
    a[3].plot(x, 1.9+1.5*np.sin(2.6*x)*np.exp(-x**2/2.2), color=LUC); a[3].axhline(1.9, color=XAM, lw=.6, ls=":")
    for k, b in enumerate(a):
        b.set_xlim(-3, 3); b.set_ylim(0, 4); truc(b, r"$x$", r"$\psi$" if k == 0 else "")
        b.set_title("("+"abcd"[k]+") "+["đa trị", "gián đoạn", "vô hạn", "chấp nhận"][k], fontsize=7.5, pad=3)
    luu(f, "ch1/figWfProp.pdf")

def figDelta():
    f, a = plt.subplots(figsize=(2.5, 1.7)); x = np.linspace(-2, 2, 800)
    for s, c, l in ((1, XAM, "--"), (.4, LUC, "-."), (.15, XANH, "-")):
        a.plot(x, np.exp(-x**2/s**2)/s/np.sqrt(np.pi), color=c, ls=l, label=f"$a$ = {so(s, 2 if s == .15 else 1)}")
    a.set_xlabel(r"$x-x_0$"); a.set_ylabel(r"$\delta_a(x-x_0)$"); a.set_ylim(0, 4); phay(a, "x"); a.set_xticks([-2, -1, 0, 1, 2]); a.legend(loc="upper right")
    luu(f, "ch1/figDelta.pdf")

L = 1.0
def en(n, x): return np.where((x > 0) & (x < 1), np.sqrt(2)*np.sin(n*np.pi*x), 0)
def phi_p(n, k):
    # biến đổi Fourier của psi_n theo k = p/hbar, L = 1
    x = np.linspace(0, 1, 2001); e = np.exp(-1j*np.outer(k, x))
    return np.trapezoid(e*en(n, x), x, axis=1)/np.sqrt(2*np.pi)

def figBieuDien():
    f, a = plt.subplots(1, 3, figsize=(NHO*RONG+.35, 1.4)); x = np.linspace(-.12, 1.12, 700)
    c = np.array([.75, .60, .28])   # 0,5625 + 0,36 + 0,0784 = 1,0009, chuẩn hoá lại không đổi hai chữ số thập phân
    c = c/np.linalg.norm(c)
    psi = sum(ci*en(i+1, x) for i, ci in enumerate(c)); k = np.linspace(-16, 16, 600)
    ph = sum(ci*phi_p(i+1, k) for i, ci in enumerate(c))
    a[0].fill_between(x, psi**2, color=XANHN); a[0].plot(x, psi**2, color=XANH); a[0].set_xticks([0, .5, 1]); a[0].set_xticklabels(["0", "$L$/2", "$L$"])
    a[0].set_xlabel("$x$"); a[0].set_title(r"(a) $|\langle x|\psi\rangle|^2$", loc="left")
    a[1].fill_between(k/np.pi, abs(ph)**2, color=DON); a[1].plot(k/np.pi, abs(ph)**2, color=DO); a[1].set_xticks([-4, -2, 0, 2, 4]); a[1].set_xlabel(r"$p$ ($\pi\hbar/L$)")
    a[1].set_title(r"(b) $|\langle p|\psi\rangle|^2$", loc="left")
    a[2].vlines([1, 2, 3, 4, 5], 0, [*c**2, 0, 0], color=LUC, lw=2.2); a[2].plot([1, 2, 3, 4, 5], [*c**2, 0, 0], "o", color=LUC, ms=4.5)
    for i, v in enumerate(c**2): a[2].text(i+1.18, v+.015, so(v, 2), fontsize=7.5, ha="left")
    a[2].set_xlabel("$n$"); a[2].set_xticks(range(1, 6)); a[2].set_xlim(.4, 5.4); a[2].set_ylim(0, .68); a[2].set_yticks([0, .2, .4, .6]); a[2].set_title(r"(c) $|\langle n|\psi\rangle|^2$", loc="left")
    for b in a[:2]: b.set_yticks([]); b.set_ylim(0); b.spines["left"].set_visible(False)
    phay(a[2], "y"); luu(f, "ch1/figBieuDien.pdf")

def figDoHoThe():
    f, a = plt.subplots(2, 2, figsize=(4.3, 3.28), width_ratios=(1.55, 1)); x = np.linspace(0, 1, 1500); n = np.arange(1, 400)
    s = .05; g = np.exp(-(x-.5)**2/4/s**2)*en(1, x); g /= np.sqrt(np.trapezoid(g**2, x))
    c = np.array([np.trapezoid(en(i, x)*g, x) for i in n[:60]])
    b = a[0, 0]; b.plot(x, en(1, x)**2, color=XAM, ls="--", label="trước khi đo"); b.fill_between(x, g**2, color=XANHN); b.plot(x, g**2, color=XANH, label="ngay sau khi đo")
    b.set_xlabel("$x/L$"); b.set_ylabel(r"$|\psi|^2$ (1/$L$)"); b.text(.585, 6.2, "ngay sau\nkhi đo", color=XANH, fontsize=7.5, va="center"); b.text(.16, 1.75, "trước\nkhi đo", color=XAM, fontsize=7.5, va="bottom", ha="center"); b.set_ylim(0, 9); b.set_yticks([0, 2, 4, 6, 8]); b.set_title("(a) đo vị trí", loc="left")
    b = a[0, 1]; m = n[:15]; b.vlines(m, 0, c[:15]**2, color=XANH, lw=3); b.set_xlabel("$n$"); b.set_ylabel("xác suất có $E_n$"); b.set_xticks([1, 3, 5, 7, 9, 11]); b.set_xlim(0, 12); b.set_ylim(0, .55); b.set_title("(b) rồi đo năng lượng", loc="left")
    for i in (1, 3, 5): b.text(i+.3, c[i-1]**2+.012, so(c[i-1]**2, 2), fontsize=7.5)
    b = a[1, 0]; b.fill_between(x, g**2, color="#D9D9D9", lw=0)
    for t, co, lw in ((.02, XANH, 1.5), (.05, DO, 1.5)):
        psi = sum(ci*en(i+1, x)*np.exp(-1j*(i+1)**2*np.pi*2*t/1.0) for i, ci in enumerate(c)); b.plot(x, abs(psi)**2, color=co, lw=lw, label=f"$t$ = {so(t, 2)} "+r"$T_1$")
    b.text(.62, 1.9, "$t$ = 0", color="#444444", fontsize=7.5); b.legend(loc="upper center", ncol=2, handlelength=1.3, borderaxespad=.1, fontsize=7.2, columnspacing=1.2)
    b.set_xlabel("$x/L$"); b.set_ylabel(r"$|\psi|^2$ (1/$L$)"); b.set_ylim(0, 2.6); b.set_yticks([0, 1, 2]); b.set_title("(c) sau phép đo", loc="left")
    b = a[1, 1]; ss = np.geomspace(.015, .3, 40); E = []
    for q in ss:
        g = np.exp(-(x-.5)**2/4/q**2)*en(1, x); g /= np.sqrt(np.trapezoid(g**2, x)); E.append(np.trapezoid(np.gradient(g, x)**2, x)/np.pi**2)
    b.loglog(ss, E, color=XANH, label="tính số"); b.loglog(ss, 1+1/(4*np.pi**2*ss**2), color=DO, ls=":", label="ước lượng")
    b.set_xlabel("$s/L$"); b.set_ylabel(r"$\langle E\rangle/E_1$"); b.set_xticks([.02, .05, .1, .2]); b.set_xticklabels(["0,02", "0,05", "0,1", "0,2"]); b.minorticks_off(); b.set_yticks([1, 10, 100]); b.set_yticklabels(["1", "10", "100"]); b.legend(loc="upper right", handlelength=1.4, borderaxespad=0); b.set_ylim(.8, 250); b.set_title("(d) năng lượng", loc="left")
    for b in (a[0, 0], a[1, 0]): b.set_xticks([0, .5, 1]); b.set_xticklabels(["0", "0,5", "1"])
    phay(a[0, 1], "y"); luu(f, "ch1/figDoHoThe.pdf")

def _khung(b, r=1):
    b.set_axis_off(); b.set_aspect("equal")
def _nh3(b, x0, y0, dau, ten, mau):
    """Phân tử NH3 nhìn nghiêng: mặt phẳng ba H thẳng đứng trên hình, N ở bên trái (dau=-1) hoặc bên phải (+1)."""
    import matplotlib.patheffects as pe
    H = [(x0-.30, y0+1.35), (x0+.42, y0+.10), (x0-.30, y0-1.35)]; N = (x0+dau*1.25, y0)
    b.add_patch(Polygon(H, fc="#DDE3E8", ec=XAM, lw=.6, ls=":", zorder=1))
    sau, truoc = ([1], [0, 2]) if dau < 0 else ([1], [0, 2])
    for q in sau: b.plot([N[0], H[q][0]], [N[1], H[q][1]], color=XAM, lw=2.4, zorder=2, solid_capstyle="round")
    b.add_patch(Circle(H[1], .33, fc="w", ec="k", lw=.8, zorder=3)); b.text(*H[1], "H", ha="center", va="center", fontsize=7.5, zorder=3.1)
    for q in truoc: b.plot([N[0], H[q][0]], [N[1], H[q][1]], color="k", lw=2.4, zorder=4, solid_capstyle="round")
    b.add_patch(Circle(N, .42, fc=mau, ec="k", lw=.8, zorder=5)); b.text(*N, "N", ha="center", va="center", fontsize=9, color="w", weight="bold", zorder=6)
    for q in truoc: b.add_patch(Circle(H[q], .33, fc="w", ec="k", lw=.8, zorder=5)); b.text(*H[q], "H", ha="center", va="center", fontsize=7.5, zorder=6)
    b.plot([x0, x0], [y0-2.0, y0+2.0], color=XAM, lw=.6, ls=(0, (4, 3)), zorder=0)
    b.text(x0, y0-2.55, ten, ha="center", va="center", fontsize=9)
def figNH3():
    f = plt.figure(figsize=(4.5, 2.95), layout="none")
    b = f.add_axes([0, .47, .64, .46]); _khung(b); b.set_xlim(-2.1, 7.1); b.set_ylim(-3.0, 2.3)
    _nh3(b, 0, 0, -1, r"$|{\rm L}\rangle$", XANH); _nh3(b, 5.0, 0, 1, r"$|{\rm R}\rangle$", DO)
    b.annotate("", (3.75, .25), (1.25, .25), arrowprops=dict(arrowstyle="<->", lw=.9, shrinkA=0, shrinkB=0)); b.text(2.5, .45, "xuyên ngầm", ha="center", va="bottom", fontsize=7.5)
    f.text(.01, .955, "(a) hai trạng thái của phân tử", fontsize=8.5)
    b = f.add_axes([.72, .59, .26, .31]); x = np.linspace(-1.55, 1.55, 400); V = 1.0*(x**2-1)**2; b.plot(x, V, color=XAM)
    G = lambda c: np.exp(-(x-c)**2/2/.27**2)
    b.plot(x, .32+.38*G(-1), color=XANH); b.plot(x, .32+.38*G(1), color=DO, ls="--")
    b.text(-1, .8, r"$|{\rm L}\rangle$", ha="center", color=XANH); b.text(1, .8, r"$|{\rm R}\rangle$", ha="center", color=DO); b.set_ylim(0, 1.6); b.set_xlim(-1.6, 1.6); truc(b, "$z$", "$V$"); f.text(.655, .955, "(b) thế năng của N", fontsize=8.5)
    b = f.add_axes([0, .02, .60, .37]); b.set_axis_off(); b.set_xlim(0, 10); b.set_ylim(0, 10)
    b.plot([.6, 3.0], [5, 5], color=XAM); b.plot([5, 8.0], [7.6, 7.6], color=DO); b.plot([5, 8.0], [2.4, 2.4], color=XANH)
    for y in (7.6, 2.4): b.plot([3.0, 5], [5, y], color=XAM, lw=.7, ls=":")
    b.text(1.8, 5.4, "$E_0$", ha="center"); b.text(5, 8.0, r"$|{\rm A}\rangle$", color=DO); b.text(5, .9, r"$|{\rm S}\rangle$", color=XANH)
    b.annotate("", (7.3, 7.5), (7.3, 2.5), arrowprops=dict(arrowstyle="<->", lw=.8, shrinkA=0, shrinkB=0)); b.text(7.6, 5, r"$2\Delta$", va="center"); f.text(.01, .425, "(c) mức năng lượng", fontsize=8.5)
    b = f.add_axes([.72, .13, .26, .26]); t = np.linspace(0, 90, 500); T = 41.89
    b.plot(t, np.cos(np.pi*t/T)**2, color=XANH, label=r"$P_{\rm L}$"); b.plot(t, np.sin(np.pi*t/T)**2, color=DO, ls="--", label=r"$P_{\rm R}$")
    b.set_xlabel("$t$ (ps)"); b.set_xticks([0, 21, 42, 63, 84]); b.set_ylim(0, 1.3); b.set_yticks([0, .5, 1]); phay(b, "y"); b.legend(ncol=2, loc="upper center", borderaxespad=0, columnspacing=1.1, handlelength=1.5); f.text(.655, .425, "(d) xác suất", fontsize=8.5)
    luu(f, "ch1/figNH3.pdf")

def figZeno():
    f, a = plt.subplots(1, 2, figsize=(NHO*RONG+.35, 1.65)); T = 1; t = np.linspace(0, 1, 2000)
    b = a[0]
    for n, c, l in ((1, XAM, "--"), (4, LUC, "-."), (16, XANH, "-")):
        P = np.empty_like(t); p = 1.0; q = np.pi/n
        for j in range(n):
            m = (t >= j/n) & (t <= (j+1)/n); P[m] = p*np.cos(q*(t[m]-j/n)*n/2)**2+(1-p)*np.sin(q*(t[m]-j/n)*n/2)**2; p = p*np.cos(q/2)**2+(1-p)*np.sin(q/2)**2
        b.plot(t, P, color=c, ls=l, label=f"$n$ = {n}")
    b.set_xlabel(r"$t/T_\pi$"); b.set_ylabel("xác suất ở mức 1"); phay(b); b.set_ylim(0, 1.05); b.legend(loc="lower left", borderaxespad=.2); b.set_title("(a)", loc="left"); b.set_xticks([0, .5, 1])
    b = a[1]; n = np.array([1, 2, 4, 8, 16, 32, 64]); P = .5*(1-np.cos(np.pi/n)**n); b.semilogx(n, P, "o-", color=XANH, ms=4, lw=.9)
    b.set_xticks(n); b.set_xticklabels(n); b.minorticks_off(); b.set_xlabel("số lần đo $n$"); b.set_ylabel("xác suất ở mức 2"); phay(b, "y"); b.set_ylim(0, 1.08)
    for u, v in zip(n, P): b.text(u*{8: .98, 16: 1.03, 32: 1.02, 64: 1.12}.get(u, 1.1), v+{8: .075, 16: .06, 32: .045, 64: .015}.get(u, .035), so(v, 2), fontsize=7.5)
    b.set_xlim(.8, 150); b.set_title("(b)", loc="left"); print(P); luu(f, "ch1/figZeno.pdf")

# ---- giao thoa kế
def _tia(b, p, q, c=XANH, ls="-", m=True, lw=1.3):
    p, q = np.array(p, float), np.array(q, float); b.plot(*zip(p, q), color=c, ls=ls, lw=lw, zorder=2, solid_capstyle="round")
    if m:
        d = (q-p)/np.linalg.norm(q-p); e = p+.55*(q-p); b.annotate("", e+d*.18, e-d*.02, arrowprops=dict(arrowstyle="-|>", color=c, lw=0, mutation_scale=9, shrinkA=0, shrinkB=0), zorder=3)
def _bs(b, x, y, t, dx, dy, on=True):
    s = .42; b.plot([x-s, x+s], [y-s, y+s], color="#2C7FA8" if on else XAM, lw=3.2 if on else 1, alpha=.75 if on else 1, ls="-" if on else ":", zorder=4)
    b.text(x+dx, y+dy, t, fontsize=7.5, ha="center", va="center")
def _guong(b, x, y, t, dx, dy):
    s = .42; b.plot([x-s, x+s], [y-s, y+s], color="k", lw=2.2, zorder=4)
    n = np.array([-1, 1])*(.12 if y > 1.5 else -.12)
    for u in np.linspace(-.8, .8, 6): b.plot([x+u*s, x+u*s+n[0]], [y+u*s, y+u*s+n[1]], color="k", lw=.6)
    b.text(x+dx, y+dy, t, fontsize=7.5, ha="center", va="center")
def _dau(b, x, y, huong, t, so_, c=XANH):
    r = .3; th = (-90, 90) if huong == "phai" else (0, 180); b.add_patch(Wedge((x, y), r, *th, fc=c if so_ != "0 %" else "w", ec="k", lw=.8, zorder=4))
    if huong == "phai": b.text(x+.02, y+.62, t, fontsize=7.5, ha="center", va="center"); b.text(x+.02, y+1.1, so_, fontsize=8, ha="center", va="center", weight="bold")
    else: b.text(x-.42, y+.15, t, fontsize=7.5, ha="right", va="center"); b.text(x-1.28, y+.15, so_, fontsize=8, ha="right", va="center", weight="bold")
def _mz(b, bs2, D1, D2, bom=None):
    # BS1 (0,0), nhánh T sang phải tới M2 (3,0) rồi lên BS2 (3,3); nhánh R đi lên M1 (0,3) rồi sang phải
    b.set_aspect("equal"); b.set_axis_off(); b.set_xlim(-1.95, 5.3); b.set_ylim(-1.7 if bom else -1.0, 4.75)
    b.add_patch(Circle((-1.6, 0), .17, fc="#E8B33A", ec="k", lw=.7, zorder=4)); b.text(-1.6, -.5, "nguồn", fontsize=7.5, ha="center")
    ch = bom == "that"
    _tia(b, (-1.42, 0), (0, 0)); _tia(b, (0, 0), (0, 3)); _tia(b, (0, 3), (3, 3)); _tia(b, (0, 0), (1.18 if ch else 3, 0), DO, "--")
    if not ch: _tia(b, (3, 0), (3, 3), DO, "--")
    # sau BS2 hai nhánh đã chồng chất nên tia ra có màu riêng, trừ khi nhánh T bị bom chặn (chỉ còn nhánh R)
    cc = bs2 and not ch
    _tia(b, (3, 3), (4.3, 3), "k" if cc else XANH, lw=2 if cc else 1.3)
    if D2 != "0 %": _tia(b, (3, 3), (3, 4.2), XANH if ch else DO, "-" if ch else "--")
    else: b.plot([3, 3], [3, 4.2], color=XAM, lw=.7, ls=":")
    _bs(b, 0, 0, "BS1", .12, -.84); _bs(b, 3, 3, "BS2" if bs2 else "chưa có BS2", *((.62, -.62) if bs2 else (1.35, -.8)), on=bs2)
    _guong(b, 0, 3, "M1", -.65, .35); _guong(b, 3, 0, "M2", .7, -.35)
    b.text(-.32, 1.5, "R", color=XANH, ha="center", va="center"); 
    if not ch: b.text(3.33, 1.45, "T", color=DO, ha="center", va="center")
    _dau(b, 4.3, 3, "phai", "D1", D1, "k" if cc else XANH); _dau(b, 3, 4.2, "len", "D2", D2, XANH if ch else DO)
    if bom:
        b.add_patch(Circle((1.5, 0), .3, fc="#333" if ch else "w", ec="k", lw=.9, zorder=5)); b.plot([1.68, 1.85], [.24, .48], color="k", lw=1, zorder=5)
        if ch: b.plot(1.88, .52, "*", color="#E8B33A", mec="k", mew=.4, ms=8, zorder=6)
        b.text(1.5, -1.42 if ch else -1.42, "hấp thụ 50 %" if ch else "vật trong suốt", fontsize=7.5, ha="center")

def figMZ1():
    f, a = plt.subplots(1, 2, figsize=(3.7, 1.62))
    _mz(a[0], False, "50 %", "50 %"); _mz(a[1], True, "100 %", "0 %"); a[0].set_title("(a)", loc="left"); a[1].set_title("(b)", loc="left"); cat(f, "ch1/figMZ1.pdf")
def figMZb():
    f, a = plt.subplots(1, 2, figsize=(3.7, 1.62))
    _mz(a[0], True, "100 %", "0 %", "xit"); _mz(a[1], True, "25 %", "25 %", "that"); a[0].set_title("(a)", loc="left"); a[1].set_title("(b)", loc="left"); cat(f, "ch1/figMZb.pdf")

def _duong(P, **k):
    """Đường cong trơn khép kín đi qua các điểm P (spline Catmull--Rom)."""
    from scipy.interpolate import splprep, splev
    P = np.array(P+[P[0]], float); t, _ = splprep(P.T, s=0, per=True); return Polygon(np.array(splev(np.linspace(0, 1, 240), t)).T, **k)
def _meo_song(b, x, y, c="#222222"):
    """Mèo ngồi nhìn thẳng."""
    b.add_patch(_duong([(x-.50, y), (x-.56, y+.35), (x-.36, y+.95), (x-.16, y+1.30), (x+.16, y+1.30), (x+.36, y+.95), (x+.56, y+.35), (x+.50, y), (x, y-.05)], fc=c, ec="none"))
    t = np.linspace(0, 1, 60); b.plot(x+.45+.62*np.sin(2.7*t), y+.10+1.15*t, color=c, lw=3.0, solid_capstyle="round")
    b.add_patch(matplotlib.patches.Ellipse((x, y+1.55), .86, .74, fc=c, ec="none"))
    for s in (-1, 1):
        b.add_patch(Polygon([(x+s*.42, y+1.55), (x+s*.40, y+2.18), (x+s*.08, y+1.86)], fc=c, ec=c, lw=.6, joinstyle="round"))
        b.add_patch(matplotlib.patches.Ellipse((x+s*.18, y+1.60), .17, .21, fc="w", ec="none")); b.add_patch(matplotlib.patches.Ellipse((x+s*.18, y+1.60), .06, .17, fc="k", ec="none"))
        for q in (-.05, .06): b.plot([x+s*.14, x+s*.62], [y+1.41, y+1.41+q*1.6], color=XAM, lw=.5)
        b.add_patch(matplotlib.patches.Ellipse((x+s*.20, y+.02), .34, .20, fc=c, ec="w", lw=.5))
    b.add_patch(Polygon([(x-.06, y+1.46), (x+.06, y+1.46), (x, y+1.39)], fc="w", ec="none"))
    b.add_patch(_duong([(x-.17, y+.95), (x+.17, y+.95), (x+.14, y+.50), (x, y+.36), (x-.14, y+.50)], fc="w", ec="none"))
def _meo_chet(b, x, y, c="#222222"):
    """Mèo nằm nghiêng, bốn chân duỗi, đầu ở bên trái."""
    b.add_patch(_duong([(x-.75, y+.10), (x-.85, y+.42), (x-.45, y+.74), (x+.35, y+.76), (x+.86, y+.52), (x+.92, y+.18), (x+.55, y), (x-.35, y)], fc=c, ec="none"))
    for u, v, w in ((-.50, -.66, 1.18), (-.28, -.34, 1.26), (.42, .50, 1.26), (.66, .84, 1.18)): b.plot([x+u, x+v], [y+.6, y+w], color=c, lw=3.2, solid_capstyle="round")
    t = np.linspace(0, 1, 40); b.plot(x+.85+.75*t, y+.20-.12*np.sin(3.1*t), color=c, lw=3.0, solid_capstyle="round")
    b.add_patch(matplotlib.patches.Ellipse((x-1.12, y+.38), .74, .72, fc=c, ec="none"))
    for p in ([(-1.42, .52), (-1.72, .86), (-1.24, .74)], [(-1.10, .70), (-1.02, 1.12), (-.80, .62)]): b.add_patch(Polygon([(x+u, y+v) for u, v in p], fc=c, ec=c, lw=.6, joinstyle="round"))
    for u in (-1.28, -1.00):
        for s in (-1, 1): b.plot([x+u-.075, x+u+.075], [y+.42-s*.075, y+.42+s*.075], color="w", lw=1.1, solid_capstyle="round")
    b.plot([x-1.20, x-1.14, x-1.08], [y+.20, y+.235, y+.20], color="w", lw=.8)
def _hop(b, x, chet, t):
    W, H = 6.0, 3.9; q = .42
    b.add_patch(Polygon([(x, H), (x+q, H+q), (x+W+q, H+q), (x+W, H)], fc="#E4E4E4", ec="k", lw=.9, joinstyle="round")); b.add_patch(Polygon([(x+W, 0), (x+W+q, q), (x+W+q, H+q), (x+W, H)], fc="#C9C9C9", ec="k", lw=.9, joinstyle="round"))
    b.add_patch(Rectangle((x, 0), W, H, fc="w", ec="k", lw=1.1)); b.add_patch(Rectangle((x+.05, .05), W-.1, .22, fc="#D8D8D8", ec="none"))
    # nguồn phóng xạ và máy đếm
    b.add_patch(Rectangle((x+.35, 2.45), .85, .85, fc="#F6E7A8", ec="k", lw=.8))
    for a in (90, 210, 330): b.add_patch(Wedge((x+.775, 2.875), .31, a-30, a+30, fc="k", ec="none"))
    b.add_patch(Circle((x+.775, 2.875), .07, fc="#F6E7A8", ec="k", lw=.5))
    b.add_patch(FancyBboxPatch((x+1.95, 2.68), .75, .40, boxstyle="round,pad=0,rounding_size=.1", fc="#CFCFCF", ec="k", lw=.8))
    if chet: b.annotate("", (x+1.95, 2.88), (x+1.24, 2.88), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.3, mutation_scale=8, shrinkA=0, shrinkB=0))
    # búa quay quanh trục, lọ độc
    P = np.array([x+2.33, 2.55]); b.plot([P[0], P[0]], [2.68, P[1]], color="k", lw=1.2)
    a = np.radians(-88 if chet else -28); d = np.array([np.cos(a), np.sin(a)]); n = np.array([-d[1], d[0]]); L = 1.25; E = P+L*d
    b.plot([P[0], E[0]], [P[1], E[1]], color="k", lw=2.0, solid_capstyle="round"); b.add_patch(Polygon([E+.17*d+.33*n, E+.17*d-.33*n, E-.17*d-.33*n, E-.17*d+.33*n], fc="k", ec="k", lw=.5)); b.add_patch(Circle(P, .09, fc="w", ec="k", lw=.8))
    X = x+2.05
    if not chet:
        b.add_patch(Polygon([(X, .27), (X+.72, .27), (X+.72, .85), (X+.48, 1.08), (X+.48, 1.30), (X+.24, 1.30), (X+.24, 1.08), (X, .85)], fc="w", ec="k", lw=.9, joinstyle="round")); b.add_patch(Polygon([(X+.04, .31), (X+.68, .31), (X+.68, .68), (X+.04, .68)], fc=DON, ec="none")); b.add_patch(Rectangle((X+.20, 1.26), .32, .14, fc="k", ec="none"))
    else:
        for p in ([(-.05, .27), (.20, .27), (.12, .62)], [(.24, .27), (.52, .27), (.44, .74), (.34, .48)], [(.58, .27), (.92, .27), (.80, .52)]): b.add_patch(Polygon([(X+u, v) for u, v in p], fc="w", ec="k", lw=.8, joinstyle="round"))
        b.add_patch(matplotlib.patches.Ellipse((X+.40, .22), 1.5, .16, fc=DON, ec="none", zorder=.9))
        for k, (u, v) in enumerate(((-.45, .75), (1.05, .85), (1.25, 1.35), (-.35, 1.25))): b.add_patch(Circle((X+u, v), .06+.02*(k % 3), fc="none", ec=DO, lw=.8))
    _meo_chet(b, x+4.62, .27) if chet else _meo_song(b, x+4.55, .30)
    b.text(x+W/2+.2, -.55, t, ha="center", fontsize=8.5)
def figSchCat():
    w, h = 118/25.4, 42/25.4; f, b = plt.subplots(figsize=(w, h)); f.set_layout_engine("none"); b.set_position([0, 0, 1, 1]); b.set_axis_off(); b.set_xlim(-2.45, 15.35); b.set_ylim(-1.05, -1.05+17.8*h/w); b.set_aspect("equal")
    _hop(b, 0, False, "chưa phân rã, mèo sống"); _hop(b, 7.85, True, "đã phân rã, mèo chết"); b.text(7.13, 2.0, "+", fontsize=17, ha="center", va="center"); b.text(-1.72, 2.0, r"$\frac{1}{\sqrt{2}}$", fontsize=14, ha="center", va="center")
    # một cặp ngoặc bao cả hai hộp, vì thừa số chuẩn hoá nhân với cả tổng
    u = np.radians(np.linspace(-62, 62, 60)); R = 2.65
    for x0, d in ((-.40, -1), (14.65, 1)): b.plot(x0+d*R*(np.cos(u)-np.cos(u[0]))*.42, 2.05+R*np.sin(u)*1.02, color="k", lw=1.2)
    cat(f, "ch1/figSchCat.pdf")
def figBaKinh():
    """Ba cách đặt kính phân cực. Độ dày của chùm tỉ lệ với số photon, nhãn là phần trăm số photon đã qua kính thứ nhất."""
    f, X = plt.subplots(3, 1, figsize=(3.64, 2.36), gridspec_kw=dict(hspace=.02))
    def chum(b, x0, x1, I, goc=None):
        if I > 0: b.add_patch(Rectangle((x0, -.34*I**.5 if False else -.36*I), x1-x0, .72*I, fc=XANHN, ec=XANH, lw=.5, zorder=1))
        else: b.plot([x0, x1], [0, 0], color=XAM, lw=.6, ls=":")
        if goc is not None:
            a = np.radians(90-goc); xm = (x0+x1)/2; b.annotate("", (xm+.42*np.cos(a), .42*np.sin(a)), (xm-.42*np.cos(a), -.42*np.sin(a)), arrowprops=dict(arrowstyle="<->", color=DO, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=8), zorder=3)
    def kinh(b, x, goc):
        from matplotlib.transforms import Affine2D
        e = matplotlib.patches.Ellipse((x, 0), .62, 1.5, fc="w", ec="k", lw=1, zorder=4); b.add_patch(e); a = np.radians(90-goc)
        for s in np.linspace(-1.3, 1.3, 11):
            # vạch song song với trục truyền qua, cắt theo viền elip
            d = np.array([np.cos(a), np.sin(a)]); c = np.array([-d[1], d[0]])*s*np.hypot(.31*d[1], .75*d[0])/1.35; M = np.array([1/.31**2, 1/.75**2]); A, B, C = (M*d*d).sum(), (M*c*d).sum(), (M*c*c).sum()-1; r = B*B-A*C
            if r > 0: p, q = (c+d*(-B+w*r**.5)/A for w in (1, -1)); b.plot([x+p[0], x+q[0]], [p[1], q[1]], color=XAM, lw=.6, zorder=5)
        b.text(x, -.98, f"{goc}°", ha="center", va="center", fontsize=8)
    for b, ds, ten in zip(X, ([(0, 1), (90, 0)], [(0, 1), (45, .5), (90, .25)], [(0, 1), (30, .75), (60, .5625), (90, .421875)]), ("(a)", "(b)", "(c)")):
        b.set_axis_off(); b.set_xlim(-.55, 10.6); b.set_ylim(-1.25, .95); b.text(-.5, .62, ten, fontsize=8.5)
        xs = np.linspace(2.2, 8.2, len(ds)); b.add_patch(Rectangle((.3, -.36), xs[0]-.3, .72, fc="#DDDDDD", ec=XAM, lw=.5, zorder=1)); b.text((.3+xs[0]-.31)/2, 0, "không\nphân cực", ha="center", va="center", fontsize=7, zorder=3, linespacing=1.0)
        for k, (g, I) in enumerate(ds):
            kinh(b, xs[k], g); x1 = xs[k+1] if k+1 < len(ds) else 9.75; chum(b, xs[k], x1, I, g if I > 0 else None)
            b.text((xs[k]+x1)/2 if k+1 < len(ds) else 9.85, .62 if k+1 < len(ds) else 0, "100 %" if k == 0 else {0: "0 %", .5: "50 %", .25: "25 %", .75: "75 %", .5625: "56 %", .421875: "42 %"}[I], ha="center" if k+1 < len(ds) else "left", va="center", fontsize=8, weight="bold" if k+1 == len(ds) else "normal")
    luu(f, "ch1/figBaKinh.pdf")

def _lo_xo(b, x0, x1, y, mau, chieu, lw=1.3):
    """Ánh sáng phân cực tròn vẽ như một lò xo, hai chiều quay là hai hình đối xứng gương. Nửa phía sau vẽ nhạt hơn."""
    t = np.linspace(0, 1, 900); n = round((x1-x0)/.42); f = 2*np.pi*n*t; A = .2
    x = x0+(x1-x0)*t+chieu*.13*np.sin(f)*np.clip(8*t, 0, 1)*np.clip(8*(1-t), 0, 1); Y = y+A*np.cos(f); sau = np.sin(f) < 0
    for k, (c, w, z) in enumerate(((.45, .8, 2), (1, lw, 3))):
        v = np.where(sau if k == 0 else ~sau, Y, np.nan); m = np.array(matplotlib.colors.to_rgb(mau)); b.plot(x, v, color=1-(1-m)*c, lw=w, zorder=z, solid_capstyle="round")
def _hop3d(b, x, y, mau, lech, c=.3, ls="-"):
    """Một hình lập phương nhìn từ hai vị trí hơi khác nhau."""
    d = np.array([lech*.16, .13]); a = np.array([[-c, -c], [c, -c], [c, c], [-c, c], [-c, -c]])/1.35+(x, y-.05)
    b.plot(*a.T, color=mau, lw=1.1, ls=ls, zorder=6); q = a+d+(0, .05)
    b.plot(*q[1:4].T, color=mau, lw=1.1, ls=ls, zorder=6) if lech > 0 else b.plot(*q[[2, 3, 4]].T, color=mau, lw=1.1, ls=ls, zorder=6)
    for k in ((1, 2, 3) if lech > 0 else (2, 3, 0)): b.plot(*zip(a[k], q[k]), color=mau, lw=1.1, ls=ls, zorder=6)
def figKinh3D():
    """Kính xem phim ba chiều dùng phân cực tròn."""
    f = plt.figure(figsize=(4.45, 1.95), layout="none"); b = f.add_axes([0, 0, 1, 1]); b.set_axis_off(); b.set_aspect("equal"); b.set_xlim(-.95, 9.35); b.set_ylim(-2.25, 2.25)
    b.add_patch(Polygon([(-.55, -1.15), (.55, -1.5), (.55, 1.5), (-.55, 1.15)], fc="#F1F1F1", ec="k", lw=.9, zorder=1))
    _hop3d(b, -.08, 0, XANH, 1, .36); _hop3d(b, .12, 0, DO, -1, .36, (0, (3, 1.2))); b.text(0, -1.95, "màn ảnh", ha="center", va="center", fontsize=8)
    for y, mau, chieu, ten, mat in ((1.0, XANH, 1, r"|{\rm R}\rangle", "mắt phải"), (-1.0, DO, -1, r"|{\rm L}\rangle", "mắt trái")):
        _lo_xo(b, .85, 4.05, y+.3, XANH, 1); _lo_xo(b, .85, 4.05, y-.3, DO, -1)
        b.add_patch(matplotlib.patches.Ellipse((4.4, y), .46, 1.4, fc=XANHN if mau == XANH else DON, ec="k", lw=1, zorder=4)); b.text(4.4, y, f"${ten}$", ha="center", va="center", fontsize=8, zorder=5)
        _lo_xo(b, 4.75, 6.25, y+.3*chieu, mau, chieu)
        m = y+.3*chieu*.0; u = np.linspace(-1, 1, 60); b.plot(6.95+.42*u, m+.24*(1-u**2), color="k", lw=1, zorder=5); b.plot(6.95+.42*u, m-.24*(1-u**2), color="k", lw=1, zorder=5)
        b.add_patch(Circle((6.95, m), .17, fc=mau, ec="k", lw=.6, zorder=5)); b.add_patch(Circle((6.95, m), .07, fc="k", zorder=6)); b.text(6.95, m-.47, mat, ha="center", va="center", fontsize=8)
        b.add_patch(Rectangle((7.85, y-.55), 1.2, 1.1, fc="#F1F1F1", ec=XAM, lw=.7, zorder=1)); _hop3d(b, 8.45-.03*chieu, y, mau, chieu, .36, "-" if mau == XANH else (0, (3, 1.2)))
    b.plot([4.4, 4.4], [.3, -.3], color="k", lw=1.6, zorder=3)
    b.text(.95, 1.78, r"$|{\rm R}\rangle$", color=XANH, fontsize=8.5, ha="left", va="center"); b.text(.95, -1.82, r"$|{\rm L}\rangle$", color=DO, fontsize=8.5, ha="left", va="center")
    b.text(4.4, -1.95, "kính", ha="center", va="center", fontsize=8); b.text(8.45, -1.95, "ảnh nhìn thấy", ha="center", va="center", fontsize=8)
    cat(f, "ch1/figKinh3D.pdf")
def figAllyl():
    """(a) Liên kết sigma do các hàm sp2 nằm trên trục, (b) ba hàm 2p_z vuông góc với mặt phẳng, (c) mây điện tử pi ở mức thấp nhất, ở trên và dưới trục, (d) ba mức năng lượng của điện tử pi."""
    import ch05_hybridization as h; from skimage.measure import marching_cubes
    f = plt.figure(figsize=(4.7, 3.75), layout="none"); nhin = (20, -74)
    g = np.radians(62); C = np.array([[-1.39*np.sin(g), -1.39*np.cos(g), 0], [0, 0, 0], [1.39*np.sin(g), -1.39*np.cos(g), 0]])+(0, .35, 0)
    def huong(a, d): a = np.radians(a); return np.array([np.cos(a), np.sin(a), 0])*d
    g1 = np.degrees(np.arctan2(*(C[1]-C[0])[[1, 0]])); g3 = np.degrees(np.arctan2(*(C[1]-C[2])[[1, 0]]))
    Hs = [(1, C[1]+huong(90, 1.08))]+[(0, C[0]+huong(g1+s, 1.08)) for s in (120, -120)]+[(2, C[2]+huong(g3+s, 1.08)) for s in (120, -120)]
    bi = [(h.cau(c, .18), "#4A4A4A") for c in C]+[(h.cau(q, .13), "#D8D8D8") for _, q in Hs]
    khung = [(h.thanh(C[i], C[i+1], .07), "#8A8A8A") for i in (0, 1)]+[(h.thanh(C[i], q, .055), "#8A8A8A") for i, q in Hs]+bi
    sau = C[np.argsort(-C[:, 1])]; O = [[-.03, .44, .56, .64], [.47, .44, .56, .64], [-.03, -.06, .56, .64]]
    # (a) ba hàm sp2 của mỗi nguyên tử, hướng theo các liên kết
    ax, sang = h.o_hinh(f, O[0], nhin, 1.72, f=.8)
    lan = [(i, C[j]-C[i], .80) for i, j in ((0, 1), (1, 0), (1, 2), (2, 1))]+[(i, q-C[i], .80) for i, q in Hs]
    for i, e, d in sorted(lan, key=lambda t: -C[t[0]][1]-.5*t[1][1]): h.thuy(ax, e, 1/3, "#1F6C9E", sang, 8, dai=d, mu=5, tam=C[i])
    h.khoi_chung(ax, bi, sang, zorder=12)
    # (b) ba hàm 2p_z
    ax, sang = h.o_hinh(f, O[1], nhin, 1.72, f=.8)
    for c in sau: h.thuy(ax, (0, 0, -1), 0, "#B5121B", sang, 6, dai=1.0, mu=4, tam=c)
    h.khoi_chung(ax, khung, sang, zorder=10)
    for c in sau: h.thuy(ax, (0, 0, 1), 0, "#B5121B", sang, 14, dai=1.0, mu=4, tam=c)
    for i, c in enumerate(C): ax.text(c[0], c[1], 1.28, str(i+1), fontsize=8, ha="center", va="center", zorder=30)
    # (c) mặt đẳng mức của tổ hợp (1, căn 2, 1)/2 của ba hàm 2p_z, điện tích hiệu dụng 3,25, đơn vị angstrom
    ax, sang = h.o_hinh(f, O[2], nhin, 1.72, f=.8); n = 90; x, y, z = (np.linspace(-a, a, n) for a in (2.4, 2., 1.6)); X, Y, Z = np.meshgrid(x, y, z, indexing="ij")
    P = sum(c*Z*np.exp(-3.25/2/.529*np.sqrt((X-q[0])**2+(Y-q[1])**2+Z**2)) for c, q in zip((.5, .5**.5, .5), C))
    V, F, _, _ = marching_cubes(P, .30*P.max(), spacing=[a[1]-a[0] for a in (x, y, z)]); T = (V+(x[0], y[0], z[0]))[F]
    N = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); T = T if (N*(T.mean(1)-T.mean(1).mean(0))).sum() > 0 else T[:, ::-1]
    h.khoi_chung(ax, [((T*(1, 1, -1))[:, ::-1], "#B5121B")], sang, zorder=6)
    h.khoi_chung(ax, khung, sang, zorder=10); h.khoi_chung(ax, [(T, "#B5121B")], sang, zorder=14)
    for x0, y0, t in ((.25, .545, r"liên kết $\sigma$ trên trục"), (.75, .545, r"ba hàm 2p$_z$"), (.25, .035, r"liên kết $\pi$ ở trên và dưới trục")): f.text(x0, y0, t, fontsize=8, ha="center")
    for x0, y0, t in ((.01, .96, "(a)"), (.51, .96, "(b)"), (.01, .45, "(c)"), (.51, .45, "(d)")): f.text(x0, y0, t, fontsize=8.5)
    b = f.add_axes([.53, .03, .46, .41]); b.set_axis_off(); b.set_xlim(-1.1, 10); b.set_ylim(-2.15, 2.5)
    r = 2**.5
    for E, ten, v, e in ((-r, r"$-\sqrt{2}\,t$", (.5, r/2, .5), 2), (0, "$0$", (r/2, 0, -r/2), 1), (r, r"$\sqrt{2}\,t$", (.5, -r/2, .5), 0)):
        b.plot([2.3, 5.0], [E, E], color="k", lw=1.3); b.text(2.0, E, ten, ha="right", va="center", fontsize=8.5)
        for k in range(e):
            x = 3.65+(.45*(2*k-1) if e == 2 else 0); d = 1 if k == 0 else -1; b.annotate("", (x, E+.42*d), (x, E-.42*d), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.1, mutation_scale=8, shrinkA=0, shrinkB=0), zorder=4)
        b.plot([6.3, 9.3], [E, E], color=XAM, lw=.7, zorder=1)
        for x, c in zip((6.3, 7.8, 9.3), v):
            if c: b.plot(x, E, "o", ms=17*abs(c), mfc=XANH if c > 0 else DO, mec="k", mew=.5, zorder=3); b.text(x, E, "+" if c > 0 else "−", color="w", ha="center", va="center", fontsize=8, zorder=4)
            else: b.plot(x, E, "o", ms=3, mfc="w", mec="k", mew=.7, zorder=3)
    for x, t in zip((6.3, 7.8, 9.3), "123"): b.text(x, -2.1, t, ha="center", va="center", fontsize=8)
    b.annotate("", (-.55, 1.95), (-.55, -1.9), arrowprops=dict(arrowstyle="-|>", color="k", lw=.8, mutation_scale=8, shrinkA=0, shrinkB=0)); b.text(-.3, 1.95, "$E$", fontsize=8.5, va="center")
    luu(f, "ch1/figAllyl.pdf", dpi=400)

H = [figWfProp, figDelta, figBieuDien, figDoHoThe, figNH3, figZeno, figMZ1, figMZb, figSchCat, figBaKinh, figKinh3D, figAllyl]
if __name__ == "__main__":
    for h in H:
        if len(sys.argv) == 1 or h.__name__ in sys.argv[1:]: h()
