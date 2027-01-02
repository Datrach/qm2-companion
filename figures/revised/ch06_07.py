"""Hình của chương 6, 7 vẽ mới hoặc vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
import sys
from figure_style import *
import figure_style
from pathlib import Path
figure_style.RA = figure_style.RA/"ch1"
sys.argv = sys.argv[:1]
import ch07_angular_momentum as c7
from matplotlib.patches import FancyArrowPatch, Arc, Rectangle, Circle, Ellipse, Polygon
def mt(ax, p, q, c="k", lw=1.2, ms=8, **k):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, **k))
def cat(fig, ten): luu(fig, ten, bbox_inches="tight", pad_inches=.02)
def D(g, r=1): g = np.radians(g); return np.array([r*np.cos(g), r*np.sin(g)])

def figHaiQuyLuat():
    """Tiên đề 5: vector quay đều trên đường tròn. Tiên đề 4: vector chuyển đột ngột về một trong hai trục."""
    f, (a, b) = plt.subplots(1, 2, figsize=(4.5, 1.95), width_ratios=(1, 1.22)); u = np.linspace(0, 90, 100)
    for x in (a, b):
        x.plot(*D(u), c=XAM, lw=.7); mt(x, (0, 0), (1.3, 0), "k", .8, 7); mt(x, (0, 0), (0, 1.3), "k", .8, 7)
        x.set_aspect("equal"); x.axis("off"); x.set_ylim(-.22, 1.48)
    a.text(1.33, 0, r"$|a_1\rangle$", va="center"); a.text(0, 1.34, r"$|a_2\rangle$", ha="center", va="bottom")
    mt(a, (0, 0), D(18), "#7FA9C4", 1.5, 9); mt(a, (0, 0), D(62), XANH, 1.7, 9)
    a.text(*(D(18, 1.05)), r"$|\psi(0)\rangle$", va="center"); a.text(*(D(62, 1.05)+(0, .02)), r"$|\psi(t)\rangle$", va="bottom", color=XANH)
    v = np.linspace(22, 55, 40); a.plot(*D(v, .62), c=XANH, lw=1.1); mt(a, D(54, .62), D(58, .62), XANH, 1.1, 7); a.text(*D(40, .70), r"$\hat{U}$", color=XANH, ha="left", va="bottom")
    a.set_xlim(-.5, 1.62); a.text(-.5, 1.46, "(a)", va="top")
    g = 36; P = D(g); mt(b, (0, 0), P, XANH, 1.7, 9); b.text(P[0]+.05, P[1]+.03, r"$|\psi\rangle$", va="bottom", color=XANH)
    b.plot([P[0], P[0]], [0, P[1]], c=XAM, lw=.7); b.plot([0, P[0]], [P[1], P[1]], c=XAM, lw=.7)
    b.text(P[0], -.05, "$c_1$", ha="center", va="top"); b.text(-.05, P[1], "$c_2$", ha="right", va="center")
    mt(b, (0, 0), (1, 0), DO, 1.9, 9); mt(b, (0, 0), (0, 1), DO, 1.9, 9)
    mt(b, P+(.05, -.05), D(4, 1.06), DO, 1.0, 7, connectionstyle="arc3,rad=-.22"); mt(b, P+(-.03, .06), D(85, 1.06), DO, 1.0, 7, connectionstyle="arc3,rad=.22")
    b.text(1.33, 0, r"$|a_1\rangle$", va="center"); b.text(0, 1.34, r"$|a_2\rangle$", ha="center", va="bottom")
    b.text(1.13, .33, r"xác suất $|c_1|^2$", color=DO, va="center", fontsize=8); b.text(.55, 1.13, r"xác suất $|c_2|^2$", color=DO, va="center", fontsize=8)
    b.set_xlim(-.5, 2.05); b.text(-.5, 1.46, "(b)", va="top"); cat(f, "figHaiQuyLuat.pdf")

def figBacThang():
    """Bậc thang trị riêng của L_z với l = 1 và l = 3/2, mũi tên ra khỏi bậc trên cùng và dưới cùng cho vector không."""
    f, X = plt.subplots(1, 2, figsize=(4.5, 2.02), layout="none"); f.subplots_adjust(0, 0, 1, 1, .04)
    for a, l, ten, nl in zip(X, (1, 1.5), "ab", ("1", r"\frac{3}{2}")):
        ms = np.arange(-l, l+.1); r = np.sqrt(l*(l+1)); T = 2.72
        for s in (1, -1):
            y0, y1 = sorted((s*r, s*T)); a.add_patch(Rectangle((-.05, y0), 2.1, y1-y0, fc="#E6E6E6", lw=0)); a.plot([-.05, 2.05], [s*r]*2, c=XAM, lw=.8)
            a.text(2.12, s*r, ("" if s > 0 else "−")+rf"$\sqrt{{l(l+1)}}$", va="center", fontsize=8, color="#444")
            a.text(.55 if s > 0 else 1.45, s*(l+.5+.5), "0", ha="center", va="center", fontsize=9)
        for m in ms:
            a.plot([.2, 1.8], [m, m], c="k", lw=1.6, solid_capstyle="round")
            t = {0: "0", 1: "1", -1: "−1", .5: r"$\frac{1}{2}$", -.5: r"$-\frac{1}{2}$", 1.5: r"$\frac{3}{2}$", -1.5: r"$-\frac{3}{2}$"}[m]
            a.text(-.14, m, t, ha="right", va="center", fontsize=8.5 if l == 1 else 9.5)
            mt(a, (.55, m+.06), (.55, m+(.94 if m < l else .82)), XANH, 1.2, 8); mt(a, (1.45, m-.06), (1.45, m-(.94 if m > -l else .82)), DO, 1.2, 8)
        k = 0 if l == 1 else .5
        a.text(.65, k-.5, r"$\hat{L}_+$", color=XANH, va="center", ha="left"); a.text(1.36, k-.5, r"$\hat{L}_-$", color=DO, va="center", ha="right")
        a.text(-.14, 2.35, "$m$", ha="right", va="center"); a.text(1, T+.12, rf"$l={nl}$", ha="center", va="bottom", fontsize=9.5)
        a.text(-.75, T+.42, f"({ten})", va="center"); a.set_xlim(-.8, 3.15); a.set_ylim(-T-.02, T+.62); a.axis("off")
    cat(f, "figBacThang.pdf")

def figDemTrangThai():
    """Sáu trạng thái của l = 1, s = 1/2 xếp lại thành 4 + 2."""
    f, (a, b) = plt.subplots(1, 2, figsize=(4.55, 1.95), width_ratios=(1.25, 1), layout="none"); f.subplots_adjust(0, 0, 1, 1, .06)
    C = {1.5: XAM, .5: XANH, -.5: DO, -1.5: XAM}; N = {1.5: r"$\frac{3}{2}$", .5: r"$\frac{1}{2}$", -.5: r"$-\frac{1}{2}$", -1.5: r"$-\frac{3}{2}$"}
    mt(a, (-1.55, 0), (1.85, 0), "k", .8, 7); mt(a, (0, -1.0), (0, 1.25), "k", .8, 7); a.text(1.9, 0, "$m_l$", va="center"); a.text(.08, 1.24, "$m_s$", va="center")
    for m in (1.5, .5, -.5, -1.5):
        # đường m_l + m_s = m, kéo từ góc trên trái xuống góc dưới phải
        p0, p1 = {1.5: (.72, 1.3), .5: (-.3, 1.3), -.5: (-1.3, .3), -1.5: (-1.3, -.72)}[m]
        a.plot([p0, p1], [m-p0, m-p1], c=C[m], lw=1.1, zorder=1)
        if m > -1: a.text(p0-.03, m-p0+.02, N[m], ha="right", va="bottom", color=C[m], fontsize=9.5)
        else: a.text(p1+.05, m-p1-.02, N[m], ha="left", va="top", color=C[m], fontsize=9.5)
        for x in (-1, 0, 1):
            for y in (.5, -.5):
                if abs(x+y-m) < .01: a.plot(x, y, "o", c=C[m], ms=6, zorder=3)
    for x in (-1, 1): a.plot([x, x], [-.035, .035], c="k", lw=.8); a.text(x-(.0), -.07, str(x).replace("-", "−"), ha="center", va="top", fontsize=8)
    for y, t in ((.5, r"$\frac{1}{2}$"), (-.5, r"$-\frac{1}{2}$")): a.plot([-.035, .035], [y, y], c="k", lw=.8); a.text(1.42, y, "$m_s=$"+t, ha="left", va="center", fontsize=8.5)
    a.set_xlim(-1.75, 2.25); a.set_ylim(-1.1, 1.4); a.set_aspect("equal"); a.axis("off"); a.text(-1.75, 1.38, "(a)", va="top")
    for x0, ms, t in ((.3, (1.5, .5, -.5, -1.5), r"$j=\frac{3}{2}$"), (1.75, (.5, -.5), r"$j=\frac{1}{2}$")):
        for m in ms: b.plot([x0, x0+1], [m, m], c=C[m], lw=2, solid_capstyle="round")
        b.text(x0+.5, 1.85, t, ha="center", va="bottom", fontsize=9.5)
    for m in C: b.text(.12, m, N[m], ha="right", va="center", fontsize=9.5)
    b.text(.12, 2.05, "$m_j$", ha="right", va="center"); b.set_xlim(-.75, 2.9); b.set_ylim(-1.8, 2.5); b.axis("off"); b.text(-.75, 2.45, "(b)", va="top")
    cat(f, "figDemTrangThai.pdf")

# ---- hình cũ vẽ lại: sửa nét đứt mảnh thành nét liền trong mã của ch07_angular_momentum.py
def sua(ten, *cap):
    import inspect; s = inspect.getsource(getattr(c7, ten))
    for x, y in cap: assert s.count(x) >= 1, (ten, x); s = s.replace(x, y)
    s = s.replace('"ch1/', '"'); ns = dict(c7.__dict__); ns["non"] = non; exec(s, ns); ns["cat"] = cat; ns[ten]()
import inspect
_ns = dict(c7.__dict__); exec(inspect.getsource(c7.non).replace("c=XAM, lw=.5, ls=(0, (3, 2))", "c=XAM, lw=.6"), _ns); non = _ns["non"]
def figLLz(): sua("figLLz")
def figSSz(): sua("figSSz")
def figBloch(): sua("figBloch", ("c=XAM, lw=.9, ls=(0, (4, 2.5))", "c=DO"), ('"vector thông thường", color=XAM', '"vector thông thường", color=DO'), ("c=DO, lw=.6, ls=(0, (2, 2))", "c=DO, lw=.7"))
def figHTermSymbol(): sua("figHTermSymbol", ("c=XAM, lw=.5, ls=(0, (3, 2)), zorder=1", 'c="#555555", lw=.6, zorder=1'), (r"4{,}5\cdot10^{-5}$ eV", r"4{,}5\times10^{-5}$ eV"), ('S("P", "3/2"), LUC, -.05)', 'S("P", "3/2"), LUC, -.13)'), ("(5.92, b3, a2), (5.63, b2, a2), (4.68, b2, a1)", "(5.82, b3, a2), (5.55, b2, a2), (4.64, b2, a1)"))
for h in (figHaiQuyLuat, figBacThang, figDemTrangThai, figLLz, figSSz, figBloch, figHTermSymbol): h()
