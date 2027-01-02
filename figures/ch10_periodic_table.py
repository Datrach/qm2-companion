"""Các bảng tuần hoàn của chương 10. Chạy: python3 ch10_periodic_table.py [tên hàm...]
Mọi hình vẽ theo mm ở cỡ tự nhiên, chữ không nhỏ hơn 7 pt, chèn vào sách không dùng width=.
Tên và khối lượng nguyên tử: elements.csv (IUPAC, CIAAW). Các số liệu khác: ch10_element_data.csv."""
import csv, re, sys
from figure_style import *
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch, Circle
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
plt.rcParams["figure.constrained_layout.use"] = False; plt.rcParams["hatch.linewidth"] = .5
MM = 1/25.4; F = "TeX Gyre Heros Cn"; VIEN = "#5A6570"
E_ = {int(r[0]): r[1:] for r in csv.reader(open(Path(__file__).with_name("elements.csv")))}; assert len(E_) == 118
D_ = {int(r["Z"]): r for r in csv.DictReader(l for l in open(Path(__file__).with_name("ch10_element_data.csv")) if l[0] != "#")}; assert len(D_) == 118
VI = dict(N="nitơ", Na="natri", Al="nhôm", S="lưu huỳnh", K="kali", Fe="sắt", Cu="đồng", Zn="kẽm", Ag="bạc", Sn="thiếc", Au="vàng", Hg="thuỷ ngân", Pb="chì")
CK = [(1, 2), (3, 10), (11, 18), (19, 36), (37, 54), (55, 86), (87, 118)]
def vitri(Z, yf=(8.35, 9.35), lu=False):
    """(cột, hàng) dạng vừa. lu=True: khối f 14 cột La--Yb, Ac--No, còn Lu, Lr đứng ở nhóm 3."""
    c = 70 if lu else 71
    if 57 <= Z <= c: return Z-57+3+lu*.5, yf[0]
    if 89 <= Z <= c+32: return Z-89+3+lu*.5, yf[1]
    for p, (a, b) in enumerate(CK, 1):
        if a <= Z <= b:
            k = Z-a+1
            if p == 1: return (1 if k == 1 else 18), 1
            if p in (2, 3): return (k if k <= 2 else k+10), p
            if p in (4, 5): return k, p
            return (k if k <= 2 else k-14), p
KIEM = {3, 11, 19, 37, 55, 87}; THO = {4, 12, 20, 38, 56, 88}; AK = {5, 14, 32, 33, 51, 52, 85}; PK = {1, 6, 7, 8, 15, 16, 34}; HAL = {9, 17, 35, 53}; KT = {2, 10, 18, 36, 54, 86}
YEU = {13, 31, 49, 50, 81, 82, 83, 84, 30, 48, 80, 112}
def nhom(Z):
    if Z in KIEM: return 0
    if Z in THO: return 1
    if 57 <= Z <= 71: return 3
    if 89 <= Z <= 103: return 4
    if Z in YEU: return 5
    if Z in AK: return 6
    if Z in PK: return 7
    if Z in HAL: return 8
    if Z in KT: return 9
    if Z in (109, 110, 111) or Z >= 113: return 10
    return 2
MAUN = ["#F3C9BE", "#F6DDB8", "#D6E4EF", "#CFE6D6", "#E3DCEE", "#DDE0E3", "#D8E6C2", "#FFF3C4", "#F2D3E1", "#C6DFE6", "#FFFFFF"]
TEN = ["kim loại kiềm", "kim loại kiềm thổ", "kim loại chuyển tiếp", "lanthanoid", "actinoid", "kim loại yếu", "á kim", "phi kim", "halogen", "khí trơ", "chưa rõ tính chất"]
def rong(t, fs, w="normal"):
    """Bề rộng của chữ, mm"""
    return TextPath((0, 0), t, size=fs, prop=FontProperties(family=F, weight=w)).get_extents().width*.3528
def khung(w, h):
    fig = plt.figure(figsize=(w*MM, h*MM)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off"); return fig, ax
def tx(ax, x, y, t, fs=7, ha="center", va="center", **k): return ax.text(x, y, t, fontsize=fs, ha=ha, va=va, family=k.pop("family", F), **k)
def oo(ax, x, y, w, h, c, lw=.45, ec=VIEN, **k): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=ec, lw=lw, **k))
def dau_cot(ax, x0, y0, w, h, fs=8):
    for g, p in {1: 1, 2: 2, **{i: 4 for i in range(3, 13)}, **{i: 2 for i in range(13, 18)}, 18: 1}.items(): tx(ax, x0+(g-.5)*w, y0+(p-1)*h-.7, str(g), fs, va="bottom", weight="bold", color=XAM)
def dau_hang(ax, x0, y0, h, fs=8):
    for p in range(1, 8): tx(ax, x0-1.0, y0+(p-.5)*h, str(p), fs, ha="right", weight="bold", color=XAM)

NGAT = dict(phosphorus="phos-|phorus", potassium="potas-|sium", scandium="scan-|dium", vanadium="vana-|dium", chromium="chro-|mium", manganese="manga-|nese", germanium="germa-|nium", strontium="stron-|tium", zirconium="zirco-|nium", molybdenum="molyb-|denum", technetium="techne-|tium", ruthenium="ruthe-|nium", palladium="palla-|dium", praseodymium="praseo-|dymium", neodymium="neo-|dymium", promethium="prome-|thium", samarium="sama-|rium", gadolinium="gado-|linium", dysprosium="dyspro-|sium", ytterbium="ytter-|bium", protactinium="protac-|tinium", neptunium="neptu-|nium", plutonium="pluto-|nium", americium="ameri-|cium", berkelium="berke-|lium", californium="califor-|nium", einsteinium="einstei-|nium", mendelevium="mende-|levium", lawrencium="lawren-|cium", rutherfordium="ruther-|fordium", seaborgium="seabor-|gium", meitnerium="meitne-|rium", darmstadtium="darm-|stadtium", roentgenium="roent-|genium", copernicium="coper-|nicium", livermorium="liver-|morium", tennessine="tennes-|sine", oganesson="oganes-|son", beryllium="beryl-|lium", magnesium="magne-|sium", lanthanum="lantha-|num", moscovium="mosco-|vium", nihonium="niho-|nium", flerovium="flero-|vium")
def tabPeriodicTableName():
    w, h = 10.72, 10.45; x0, y0 = 4.4, 4.2; fig, ax = khung(198, y0+9.25*h+.4)
    def o(x, y, Z, s, ten, m):
        oo(ax, x, y, w, h, MAUN[nhom(Z)]); tx(ax, x+.5, y+.45, str(Z), 7, "left", "top"); tx(ax, x+w-.45, y+.45, m.replace(".", ","), 7 if rong(m, 7) < 6.9 else 6.6, "right", "top", color="#333333")
        tx(ax, x+w/2, y+4.45, s, 9.5, weight="bold", color=XANH if m[0] != "[" else DO)
        v = VI.get(s); t = ten.lower().replace("-", "")
        if v: l = [t, f"({v})"]
        elif rong(t, 7) < w-.7: l = [t]
        else: l = NGAT.get(t, t).split("|")
        for i, q in enumerate(l): 
            if rong(q, 7) > w-.35: print("rộng:", q, rong(q, 7))
            tx(ax, x+w/2, y+(8.25 if len(l) == 1 else 7.75+2.25*i), q, 7, va="center" if len(l) == 1 else "baseline")
    for Z, (s, ten, m) in E_.items():
        c, p = vitri(Z, (8.25, 9.25)); o(x0+(c-1)*w, y0+(p-1)*h, Z, s, ten, m)
    for p, a, b, c in ((6, "57–71", "La–Lu", 3), (7, "89–103", "Ac–Lr", 4)):
        oo(ax, x0+2*w, y0+(p-1)*h, w, h, MAUN[c]); tx(ax, x0+2.5*w, y0+(p-.65)*h, a, 7.5); tx(ax, x0+2.5*w, y0+(p-.35)*h, b, 7.5)
    dau_cot(ax, x0, y0, w, h); dau_hang(ax, x0, y0, h)
    X, Y = x0+2.35*w, y0-1.6; g = 15.5; oo(ax, X, Y, g, g, "w", .6)
    tx(ax, X+.7, Y+.7, "Z", 8, "left", "top", style="italic"); tx(ax, X+g-.6, Y+.7, "khối lượng", 7, "right", "top"); tx(ax, X+g/2, Y+7.3, "Kí hiệu", 9.5, weight="bold", color=XANH); tx(ax, X+g/2, Y+12.3, "tên IUPAC", 7.5)
    for i, (c, n) in enumerate(zip(MAUN, TEN)):
        x = X+20+31*(i//4); y = Y+.4+4*(i % 4); oo(ax, x, y, 3.4, 2.8, c); tx(ax, x+4.4, y+1.45, n, 8, "left")
    tx(ax, X+20, y0+1.92*h, "Kí hiệu màu đỏ: nguyên tố chưa có khối lượng nguyên tử chuẩn,\nsố trong ngoặc vuông là số khối của một đồng vị.", 8, "left", va="center", color=DO, linespacing=1.3)
    luu(fig, "ch1/tabPeriodicTableName.pdf")

def tabPeriodicTableLong():
    w, h = 3.6, 4.6; x0, y0 = 3.4, 3.6; fig, ax = khung(119.5, y0+7*h+12.2)
    def cot(Z):
        c, p = vitri(Z, lu=True)
        if 57 <= Z <= 70: return Z-57+3, 6
        if 89 <= Z <= 102: return Z-89+3, 7
        return (c if c <= 2 else c+14), p
    for Z, d in E_.items():
        c, p = cot(Z); x, y = x0+(c-1)*w, y0+(p-1)*h; oo(ax, x, y, w, h, MAUN[nhom(Z)], .4); tx(ax, x+w/2, y+h/2+.05, d[0], 7.2)
    for g in range(1, 19):
        p = 1 if g in (1, 18) else 2 if g in (2, 13, 14, 15, 16, 17) else 4; tx(ax, x0+((g if g < 3 else g+14)-.5)*w, y0+(p-1)*h-.6, str(g), 7, va="bottom", weight="bold", color=XAM)
    dau_hang(ax, x0, y0, h, 7)
    for i, (c, n) in enumerate(zip(MAUN, TEN)):
        x = x0+[0, 28, 57, 93][i % 4]; y = y0+7*h+1.8+3.6*(i//4); oo(ax, x, y, 3, 2.4, c); tx(ax, x+3.9, y+1.25, n, 7.5, "left", family=P)
    luu(fig, "ch1/tabPeriodicTableLong.pdf")

SO = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
NGOAI = [24, 29, 41, 42, 44, 45, 46, 47, 57, 58, 64, 78, 79, 89, 90, 91, 92, 93, 96, 103]
def cau_hinh(Z):
    """Các phân lớp ngoài lõi khí trơ. Bỏ f14 từ Hf, Rf trở đi và d10 của khối p, vì đã nói trong chú thích hình."""
    loi = max([z for z in (0, 2, 10, 18, 36, 54, 86) if z < Z]); e = [q for q in D_[Z]["cauhinh"].split()]
    n, bo = 0, 0
    L = []
    for q in e: L.append((int(q[0]), q[1], int(q[2:])))
    assert sum(q[2] for q in L) == Z, Z
    LOI = {0: [], 2: ["1s"], 10: ["1s", "2s", "2p"]}; LOI[18] = LOI[10]+["3s", "3p"]; LOI[36] = LOI[18]+["3d", "4s", "4p"]; LOI[54] = LOI[36]+["4d", "5s", "5p"]; LOI[86] = LOI[54]+["4f", "5d", "6s", "6p"]
    L = [q for q in L if f"{q[0]}{q[1]}" not in LOI[loi]]; assert sum(q[2] for q in L) == Z-loi, Z
    if 71 <= Z <= 86 or Z >= 103: L = [q for q in L if q[1:] != ("f", 14)]
    if any(q[1] == "p" for q in L) and Z >= 31: L = [q for q in L if q[1:] != ("d", 10)]
    return sorted(L, key=lambda q: (q[0], "spdf".index(q[1])))
def mu(ax, xc, y, L, fs=7.2):
    """Viết cấu hình, số mũ cỡ 5,4 pt nâng lên, căn giữa tại xc"""
    m = [(f"{n}{l}", str(k)) for n, l, k in L]; W = [(rong("n"+a+"n", fs)-rong("nn", fs), rong("n"+b+"n", 5.8)-rong("nn", 5.8)) for a, b in m]; g = .25; T = sum(a+b for a, b in W)+g*(len(m)-1); x = xc-T/2
    for (a, b), (p, q) in zip(m, W): tx(ax, x, y, a, fs, "left", "baseline"); tx(ax, x+p, y-1.0, b, 5.8, "left", "baseline"); x += p+q+g
    return T
MK = dict(s="#F6DDB8", p="#D8E6C2", d="#D6E4EF", f="#E3DCEE")
def khoi(Z):
    if 57 <= Z <= 70 or 89 <= Z <= 102: return "f"
    c = vitri(Z, lu=True)[0]; return "s" if c <= 2 or Z == 2 else "p" if c >= 13 else "d"
def tabPeriodicTableElecConfig():
    w, h = 10.35, 9.9; x0, y0 = 11, 4.2; fig, ax = khung(198, y0+9.3*h+.5)
    for Z, d in E_.items():
        c, p = vitri(Z, (8.3, 9.3), True); c = c+1.5 if khoi(Z) == "f" else c; x, y = x0+(c-1)*w, y0+(p-1)*h
        oo(ax, x, y, w, h, MK[khoi(Z)]); tx(ax, x+.5, y+.45, str(Z), 7, "left", "top"); tx(ax, x+w/2+(.9 if Z < 100 else 1.6), y+2.6, d[0], 9.5, weight="bold", color=XANH)
        L = cau_hinh(Z); dong = [L] if len(L) == 1 else [L[:-1], L[-1:]] if len(L) == 3 else [L]
        for i, q in enumerate(dong):
            t = mu(ax, x+w/2, y+(8.0 if len(dong) == 1 else 6.5+2.55*i), q)
            if t > w-.4: print("rộng", Z, t)
    for Z in NGOAI:
        c, p = vitri(Z, (8.3, 9.3), True); c = c+1.5 if khoi(Z) == "f" else c; ax.add_patch(Rectangle((x0+(c-1)*w+.35, y0+(p-1)*h+.35), w-.7, h-.7, fc="none", ec=DO, lw=1.1))
    dau_cot(ax, x0, y0, w, h)
    for p, c in enumerate(["", "[He]", "[Ne]", "[Ar]", "[Kr]", "[Xe]", "[Rn]"], 1):
        tx(ax, x0-1, y0+(p-.5)*h, c, 8, "right", color=XAM); tx(ax, 1.4, y0+(p-.5)*h, str(p), 8, weight="bold", color=XAM)
    for p, c in ((8.3, "[Xe]"), (9.3, "[Rn]")): tx(ax, x0+4*w-1, y0+(p-.5)*h, c, 8, "right", color=XAM)
    X = x0+2.6*w; Y = y0+.2
    for i, (k, t) in enumerate((("s", "khối s"), ("p", "khối p"), ("d", "khối d"), ("f", "khối f"))): oo(ax, X+19*i, Y, 3.6, 3, MK[k]); tx(ax, X+19*i+4.6, Y+1.55, t, 8.5, "left")
    ax.add_patch(Rectangle((X+.2, Y+6), 3.3, 3, fc="none", ec=DO, lw=1.1)); tx(ax, X+4.8, Y+7.55, "20 nguyên tố không tuân theo quy tắc đường chéo", 8.5, "left")
    tx(ax, X, Y+13.0, "Đầu hàng là lõi khí trơ. Từ Lu đến Rn lõi có thêm 4f$^{14}$, từ Lr đến Og lõi có thêm 5f$^{14}$.", 8.5, "left")
    tx(ax, X, Y+17.4, "Với các nguyên tố khối p, phân lớp d$^{10}$ đã đầy cũng không ghi.", 8.5, "left")
    luu(fig, "ch1/tabPeriodicTableElecConfig.pdf")

def figPerTabBonSo():
    """Bốn số trong mỗi ô: r (pm), I (eV), A (eV), chi."""
    w, h = 10.72, 10.45; x0, y0 = 4.4, 4.2; fig, ax = khung(198, y0+9.25*h+.4); cm = LinearSegmentedColormap.from_list("d", ["#FFFFFF", "#DCE9F1", "#A9CBE0"], 256)
    v = lambda s: so(float(s.rstrip("*")), min(2, len(s.rstrip("*").split(".")[1]))) if s else "–"
    def o(x, y, sym, Z, r, I, A, X, c):
        oo(ax, x, y, w, h, c); tx(ax, x+.6, y+.5, Z, 7, "left", "top"); tx(ax, x+w/2+(1.5 if Z.isdigit() and int(Z) > 99 else .4), y+2.35, sym, 9.5, weight="bold", color=XANH)
        tx(ax, x+.6, y+5.85, r, 7.2, "left"); tx(ax, x+w-.5, y+5.85, I, 7.2, "right"); tx(ax, x+.6, y+8.75, A, 7.2, "left", color=DO); tx(ax, x+w-.5, y+8.75, X, 7.2, "right", color=XANH)
    for Z, d in D_.items():
        if Z > 103: continue
        c, p = vitri(Z, (8.25, 9.25)); I, A, X = (v(d[k]) for k in ("I", "A", "chi")); A += "*" if d["A"].endswith("*") else ""
        o(x0+(c-1)*w, y0+(p-1)*h, d["kh"], str(Z), d["r"] or "–", I, A, X, cm((float(d["chi"])-.7)/3.28) if d["chi"] else "w")
        q = rong(A, 7.2)+rong(X, 7.2)
        if q > w-1.5: print("chật", d["kh"], q)
    for p, a, b in ((6, "57–71", "La–Lu"), (7, "89–103", "Ac–Lr")):
        oo(ax, x0+2*w, y0+(p-1)*h, w, h, "w"); tx(ax, x0+2.5*w, y0+(p-.65)*h, a, 7.5); tx(ax, x0+2.5*w, y0+(p-.35)*h, b, 7.5)
    dau_cot(ax, x0, y0, w, h); dau_hang(ax, x0, y0, h)
    X, Y = x0+2.4*w, y0-1.4; W, H = 24, 17.5; oo(ax, X, Y, W, H, "#EEF4F8", .6); tx(ax, X+1, Y+1, "Z", 8, "left", "top", style="italic"); tx(ax, X+W/2, Y+3.6, "Kí hiệu", 9.5, weight="bold", color=XANH)
    for a, b, t, c, u in ((X+1, Y+9.6, "$r$ (pm)", "k", "left"), (X+W-1, Y+9.6, "$I$ (eV)", "k", "right"), (X+1, Y+14.4, "$A$ (eV)", DO, "left"), (X+W-1, Y+14.4, "$\\chi$", XANH, "right")): ax.text(a, b, t, fontsize=8.5, ha=u, va="center", color=c)
    for i, t in enumerate(("$r$   bán kính hoá trị", "$I$   năng lượng ion hoá thứ nhất", "$A$  ái lực điện tử, dương là toả năng lượng, * là ước lượng", "$\\chi$   độ âm điện theo thang Pauling")): ax.text(X+W+4, Y+2+3.9*i, t, fontsize=8.5, va="center")
    for i in range(60): ax.add_patch(Rectangle((X+W+4+.5*i, Y+18.0), .52, 2.6, fc=cm(i/59), ec="none"))
    oo(ax, X+W+4, Y+18.0, 30, 2.6, "none", .4); ax.text(X+W+36, Y+19.3, "màu nền theo $\\chi$, từ 0,7 đến 3,98", fontsize=8.5, va="center")
    luu(fig, "ch1/figPerTabBonSo.pdf")

def _bon_bang(ten, k, kieu, w=6.5, h=6.3, moTa="", don=""):
    """Một đại lượng trên bảng tuần hoàn, theo kiểu của bản 2022. kieu: 'bi' (viên bi có đường kính tỉ lệ với giá trị) hoặc 'nen' (nền đậm nhạt theo giá trị)."""
    x0, y0 = .3, .3; fig, ax = khung(18*w+.6, 9.25*h+.6)
    g = {Z: float(d[k].rstrip("*")) for Z, d in D_.items() if Z <= 103 and d[k]}; lo, hi = min(g.values()), max(g.values())
    m1 = LinearSegmentedColormap.from_list("m1", ["#FFFFFF", "#F6D5CD", "#E58E7C"], 256); m2 = LinearSegmentedColormap.from_list("m2", ["#FFFFFF", "#BFD6E6"], 256)
    def nen(v): return "w" if v is None else m1((v-max(lo, 0))/(hi-max(lo, 0))) if v >= 0 else m2(-v/1.2)
    def bi(x, y, d):
        r = d/2; ax.add_patch(Circle((x, y), r, fc="#D9705F", ec=DO, lw=.5)); ax.add_patch(Circle((x-.30*r, y-.32*r), .36*r, fc="#F6D5CD", ec="none")); ax.add_patch(Circle((x-.36*r, y-.38*r), .16*r, fc="w", ec="none"))
    def o(x, y, sym, t, v):
        ax.add_patch(FancyBboxPatch((x+.18, y+.18), w-.36, h-.36, boxstyle="round,pad=0,rounding_size=.7", fc="w" if kieu == "bi" else nen(v), ec=VIEN, lw=.5))
        if kieu == "bi":
            tx(ax, x+w/2, y+1.75, sym, 8, weight="bold"); tx(ax, x+w/2, y+h-1.55, t, 7)
            if v: bi(x+w/2, y+h/2+.1, 4.1*v/hi)
        else: tx(ax, x+w/2, y+2.0, sym, 8.5, weight="bold"); tx(ax, x+w/2, y+h-1.75, t, 7)
    def nhan(s):
        if not s: return "–"
        n = 0 if k == "r" else min(2, len(s.rstrip("*").split(".")[1])); return so(float(s.rstrip("*")), n)+("*" if s.endswith("*") else "")
    def xy(Z):
        if 58 <= Z <= 71: return x0+(Z-58+3.6)*w, y0+7.25*h
        if 90 <= Z <= 103: return x0+(Z-90+3.6)*w, y0+8.25*h
        c, p = (3, 6) if Z == 57 else (3, 7) if Z == 89 else vitri(Z); return x0+(c-1)*w, y0+(p-1)*h
    for Z in range(1, 104): x, y = xy(Z); o(x, y, D_[Z]["kh"], nhan(D_[Z][k]), g.get(Z))
    for r, yy in ((6, 7.25), (7, 8.25)): ax.plot([x0+3*w, x0+3.6*w], [y0+(r-.3)*h, y0+(yy+.3)*h], color=VIEN, lw=.6)
    X, Y = x0+3.2*w, y0+.35*h; v = g[26]; o(X, Y, "Fe", nhan(D_[26][k]), v)
    ax.text(X+w+1.6, Y+1.8, "kí hiệu hoá học", fontsize=8, va="center"); ax.text(X+w+1.6, Y+h-1.6, moTa+(f" ({don})" if don else ""), fontsize=8, va="center")
    if kieu == "nen":
        yb = Y+h+1.1; n = 60; W = 26
        a = -1.2 if lo < 0 else lo
        for i in range(n): ax.add_patch(Rectangle((X+10+W*i/n, yb), W/n+.05, 2.2, fc=nen(a+(hi-a)*(i+.5)/n), ec="none"))
        ax.add_patch(Rectangle((X+10, yb), W, 2.2, fc="none", ec=VIEN, lw=.4)); ax.text(X+9, yb+1.1, "thấp", fontsize=8, ha="right", va="center"); ax.text(X+11+W, yb+1.1, "cao", fontsize=8, va="center")
    luu(fig, "ch1/"+ten+".pdf")
def tabPeriodicTableRadius(): _bon_bang("tabPeriodicTableRadius", "r", "bi", h=9.5, moTa="bán kính cộng hoá trị", don="pm")
def tabPeriodicTableIon(): _bon_bang("tabPeriodicTableIon", "I", "nen", moTa="năng lượng ion hoá thứ nhất", don="eV")
def tabPeriodicTableElAff(): _bon_bang("tabPeriodicTableElAff", "A", "nen", moTa="ái lực điện tử", don="eV")
def tabPeriodicTableElevity(): _bon_bang("tabPeriodicTableElevity", "chi", "nen", moTa="độ âm điện theo thang Pauling")

NG = dict(b=("#FFFFFF", "", "vụ nổ lớn"), j=("#F2C6DC", "....", "tia vũ trụ"), y=("#F7DFA3", "", "sao nhỏ hấp hối"), g=("#A9CBE0", "", "sao lớn phát nổ"), c=("#C9C9C9", "////", "sao lùn trắng phát nổ"), o=("#F0B9A6", "\\\\\\\\", "sao neutron va chạm"), z=("#FFFFFF", "", "nguyên tố nhân tạo"))
# Kiểm tra 30/12/2026. Z từ 41 đến 83: phần của quá trình s (sao nhỏ) theo bảng 4 của Prantzos và cộng sự (2020), phần còn lại là quá trình r.
S_ = dict(zip(*[iter("Nb .651 Mo .497 Ru .338 Rh .122 Pd .448 Ag .209 Cd .548 In .374 Sn .680 Sb .247 Te .192 I .032 Xe .182 Cs .157 Ba .888 La .799 Ce .848 Pr .535 Nd .615 Sm .325 Eu .049 Gd .163 Tb .072 Dy .151 Ho .074 Er .184 Tm .128 Yb .429 Lu .204 Hf .605 Ta .503 W .601 Re .154 Os .103 Ir .011 Pt .078 Au .058 Hg .548 Tl .760 Pb .831 Bi .216".split())]*2))
def phan(Z):
    """Phần đóng góp của từng nguồn. Z <= 40: Johnson (2019), riêng C và F theo Kobayashi và cộng sự (2020)."""
    kh = D_[Z]["kh"]
    if kh in ("C", "F"): return [("g", .5), ("y", .5)]
    if kh == "Mo": return [("g", .23), ("o", .27), ("y", .5)]          # 23 % là các đồng vị giàu proton (quá trình p)
    if kh in S_: return [("o", 1-float(S_[kh])), ("y", float(S_[kh]))]
    d = D_[Z]; m = d["ma_nguon"]; x = float(d["x_nguon"] or 0); f = 2*x*x/185**2 if 2*x < 185 else (4*x*185-2*x*x-185**2)/185**2
    if len(m) == 1: return [(m, 1.)]
    if len(m) == 2: return [(m[0], f), (m[1], 1-f)]
    return list(zip(m, (.45*f, .55*f, 1-f) if m == "ygb" else (.37*f, .63*f, 1-f)))
def tabPerTabOrigin():
    import matplotlib.patheffects as pe
    w, h = 6.42, 6.1; x0, y0 = 3.6, 3.7; fig, ax = khung(119.6, y0+9.2*h+.4)
    def o(x, y, P_, s, c="k"):
        a = x
        for m, f in P_:
            if m == "z": continue
            ax.add_patch(Rectangle((a, y), w*f, h, fc=NG[m][0], ec=XAM, lw=0, hatch=NG[m][1])); a += w*f
        oo(ax, x, y, w, h, "none", .5); tx(ax, x+w/2, y+h/2+.05, s, 9, weight="bold", color=c, path_effects=[pe.withStroke(linewidth=1.8, foreground="w")])
    TT = {**{z: "1" for z in range(95, 107)}, **{z: "2" for z in range(107, 113)}, 113: "3", **{z: "4" for z in range(114, 119)}}
    for Z in range(1, 119):
        c, p = vitri(Z, (8.2, 9.2)); x, y = x0+(c-1)*w, y0+(p-1)*h; nt = D_[Z]["ma_nguon"] == "z"; o(x, y, phan(Z), D_[Z]["kh"], XAM if nt else "k")
        if Z in TT: tx(ax, x+w-.4, y+.3, TT[Z], 7, "right", "top", color=DO)
    for p, a in ((6, "La–Lu"), (7, "Ac–Lr")): oo(ax, x0+2*w, y0+(p-1)*h, w, h, "w"); tx(ax, x0+2.5*w, y0+(p-.5)*h, a, 7)
    dau_cot(ax, x0, y0, w, h, 7.2); dau_hang(ax, x0, y0, h, 7.2)
    for i, k in enumerate("bjygcoz"):
        x = x0+2.45*w+(0 if i < 4 else 29.5); y = y0-1.9+4.0*(i % 4); ax.add_patch(Rectangle((x, y), 4.2, 2.9, fc=NG[k][0], ec=XAM, lw=0, hatch=NG[k][1])); oo(ax, x, y, 4.2, 2.9, "none", .5)
        if k == "z": tx(ax, x+2.1, y+1.5, "Tc", 7, weight="bold", color=XAM)
        ax.text(x+5.2, y+1.5, NG[k][2], fontsize=7.8, va="center")
    luu(fig, "ch1/tabPerTabOrigin.pdf")

def figPeriodicTableTrend():
    w, h = 3.25, 3.5; fig, ax = khung(119.6, 45); PKK = PK | HAL; HH = {"kl": ("w", ""), "pk": ("#F6D2C6", "////"), "ak": ("#CDE6D2", "...."), "kt": ("#D3CEE8", "")}
    f = lambda Z: "pk" if Z in PKK else "kt" if Z in KT else "ak" if Z in AK else "kl"
    for x0, ten, L in ((0.3, "(a)", (("kích thước nguyên tử", (16.95, 1.85), (1.4, 6.8), XANH, .36), ("tính phi kim", (.5, 5.75), (16.1, 1.1), NAU, .24))), (60.8, "(b)", (("năng lượng ion hoá", (.5, 5.75), (17.4, .4), XANH, .3), ("độ âm điện", (1.4, 6.8), (16.9, 1.85), NAU, .66)))):
        y0 = .4
        for Z in range(1, 119):
            if 57 <= Z <= 71 or 89 <= Z <= 103: continue
            c, p = vitri(Z); m = HH[f(Z)]; ax.add_patch(Rectangle((x0+(c-1)*w, y0+(p-1)*h), w, h, fc=m[0], ec="#9A9A9A", lw=.45, hatch=m[1]))
        for p in (6, 7): oo(ax, x0+2*w, y0+(p-1)*h, w, h, "w", .45, "#9A9A9A")
        for t, a, b, c, k in L:
            A, B = [(x0+q[0]*w, y0+q[1]*h) for q in (a, b)]; ax.add_patch(FancyArrowPatch(A, B, arrowstyle="-|>", mutation_scale=9, color=c, lw=1.5, shrinkA=0, shrinkB=0, zorder=4))
            g = np.degrees(np.arctan(-(B[1]-A[1])/(B[0]-A[0]))); xm, ym = A[0]+k*(B[0]-A[0]), A[1]+k*(B[1]-A[1])
            ax.text(xm, ym, t, rotation=g, rotation_mode="anchor", ha="center", va="center", fontsize=8, color=c, zorder=5, bbox=dict(fc="w", ec="none", pad=.7))
        ax.text(x0+9*w, 27.6, ten, ha="center", va="center", fontsize=8.5)
    for i, (k, t) in enumerate((("kl", "kim loại"), ("pk", "phi kim"), ("ak", "á kim"), ("kt", "khí trơ"))):
        x = 16+24*i; ax.add_patch(Rectangle((x, 31.4), 3.4, 2.7, fc=HH[k][0], ec="#9A9A9A", lw=.5, hatch=HH[k][1])); ax.text(x+4.5, 32.8, t, fontsize=8, va="center")
    ax.set_ylim(35, 0); fig.set_size_inches(119.6*MM, 35*MM); luu(fig, "ch1/figPeriodicTableTrend.pdf")
if __name__ == "__main__":
    for t in sys.argv[1:] or ["tabPeriodicTableName", "tabPeriodicTableLong", "figPeriodicTableTrend", "tabPerTabOrigin", "tabPeriodicTableElecConfig", "figPerTabBonSo"]: globals()[t]()
