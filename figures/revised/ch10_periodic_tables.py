"""Các bảng tuần hoàn của chương 10 theo một mẫu chung. Chạy: python3 ch10_periodic_tables.py
Mẫu: ô vuông, viền xám, kí hiệu đậm màu đen, số nhóm ở trên, số chu kì ở bên trái. Bốn họ màu theo khối: s cam, p lục, d lam, f tím.
Các nhóm nguyên tố là các sắc độ của họ màu đó. Bảng số liệu dùng một dải màu lam từ nhạt đến đậm."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import figure_style
import importlib.util
G = Path(__file__).resolve().parents[1]/"ch10_periodic_table.py"
s = G.read_text(); s = s.split('if __name__ == "__main__":')[0].replace("__file__", repr(str(G)))
from figure_style import *
figure_style.RA = Path(__file__).resolve().parents[2]/"fig/ch1"
exec(compile(s, str(G), "exec")); figure_style.RA = Path(__file__).resolve().parents[2]/"fig/ch1"
luu0 = luu
def luu(fig, ten, **k): luu0(fig, ten.replace("ch1/", ""), **k)
XANH = "#000000"       # kí hiệu nguyên tố màu đen trong mọi bảng
VIEN = "#7A838C"
MK = dict(s="#F6DDB8", p="#D3E3BA", d="#CFE0EE", f="#E0D6EE")
MAUN = ["#F3CD9C", "#FAEAD2", MK["d"], MK["f"], "#D2C4E6", "#F0F5E8", "#DEE9CD", "#CDDFB3", "#B9D498", "#A3C67E", "#FFFFFF"]
NG = dict(b=("#FFFFFF", "", "vụ nổ lớn"), j=("#CDBDE3", "....", "tia vũ trụ"), y=("#F6D8A8", "", "sao nhỏ hấp hối"), g=("#B9D3E8", "", "sao lớn phát nổ"), c=("#D4D4D4", "////", "sao lùn trắng phát nổ"), o=("#B7D094", "\\\\\\\\", "sao neutron va chạm"), z=("#FFFFFF", "", "nguyên tố nhân tạo"))

def so_lieu(ten, k, kieu, h=6.1, moTa="", don=""):
    w = 6.42; x0, y0 = 3.6, 3.7; fig, ax = khung(119.6, y0+9.2*h+.4)
    g = {Z: float(d[k].rstrip("*")) for Z, d in D_.items() if Z <= 103 and d[k]}; lo, hi = min(g.values()), max(g.values())
    m1 = LinearSegmentedColormap.from_list("m1", ["#FFFFFF", "#CFE0EE", "#6FA6CC"], 256); m2 = LinearSegmentedColormap.from_list("m2", ["#FFFFFF", "#F3CC95"], 256)
    def nen(v): return "w" if v is None or kieu == "bi" else m1((v-max(lo, 0))/(hi-max(lo, 0))) if v >= 0 else m2(-v/1.2)
    def o(x, y, sym, t, v):
        oo(ax, x, y, w, h, nen(v), .5)
        if kieu == "bi":
            tx(ax, x+w/2, y+1.75, sym, 9, weight="bold"); tx(ax, x+w/2, y+h-1.45, t, 7.2)
            if v: ax.add_patch(Circle((x+w/2, y+h/2+.15), 2.05*v/hi, fc="#8DB9D8", ec="#1F6C9E", lw=.6))
        else: tx(ax, x+w/2, y+2.0, sym, 9, weight="bold"); tx(ax, x+w/2, y+h-1.55, t, 7.2)
    def nhan(s):
        if not s: return "–"
        n = 0 if k == "r" else min(2, len(s.rstrip("*").split(".")[1])); return so(float(s.rstrip("*")), n)+("*" if s.endswith("*") else "")
    for Z in range(1, 104): c, p = vitri(Z, (8.2, 9.2)); o(x0+(c-1)*w, y0+(p-1)*h, D_[Z]["kh"], nhan(D_[Z][k]), g.get(Z))
    for p, a in ((6, "La–Lu"), (7, "Ac–Lr")): oo(ax, x0+2*w, y0+(p-1)*h, w, h, "w", .5); tx(ax, x0+2.5*w, y0+(p-.5)*h, a, 7)
    dau_cot(ax, x0, y0, w, h, 7.2); dau_hang(ax, x0, y0, h, 7.2)
    X, Y = x0+2.75*w, y0-2.2; o(X, Y, "Fe", nhan(D_[26][k]), g[26])
    ax.text(X+w+1.6, Y+1.8, "kí hiệu hoá học", fontsize=7.8, va="center"); ax.text(X+w+1.6, Y+h-1.5, moTa+(f" ({don})" if don else ""), fontsize=7.8, va="center")
    if kieu == "nen":
        yb = Y+h+1.2; n = 60; W = 26; a = -1.2 if lo < 0 else lo
        for i in range(n): ax.add_patch(Rectangle((X+10+W*i/n, yb), W/n+.05, 2.2, fc=nen(a+(hi-a)*(i+.5)/n), ec="none"))
        oo(ax, X+10, yb, W, 2.2, "none", .4); ax.text(X+9, yb+1.1, "thấp", fontsize=7.8, ha="right", va="center"); ax.text(X+11+W, yb+1.1, "cao", fontsize=7.8, va="center")
    luu(fig, ten+".pdf")
s2 = __import__("inspect")
def xu_huong():
    i = s.index("def figPeriodicTableTrend"); m = s[i:].replace('("#F6D2C6", "////")', f'("{MAUN[7]}", "////")').replace('("#CDE6D2", "....")', f'("{MAUN[6]}", "....")').replace('("#D3CEE8", "")', f'("{MAUN[9]}", "")').replace('"#9A9A9A"', "VIEN").replace("def figP", "def figP").replace(", XANH, .36", ', "#004878", .36').replace(", XANH, .3)", ', "#004878", .3)').replace(", NAU,", ', "#000000",')
    exec(m, globals()); figPeriodicTableTrend()
if __name__ == "__main__":
    tabPeriodicTableName(); tabPeriodicTableLong(); tabPeriodicTableElecConfig(); tabPerTabOrigin(); xu_huong()
    so_lieu("tabPeriodicTableRadius", "r", "bi", h=8.6, moTa="bán kính cộng hoá trị", don="pm")
    so_lieu("tabPeriodicTableIon", "I", "nen", moTa="năng lượng ion hoá thứ nhất", don="eV")
    so_lieu("tabPeriodicTableElAff", "A", "nen", moTa="ái lực điện tử", don="eV")
    so_lieu("tabPeriodicTableElevity", "chi", "nen", moTa="độ âm điện theo thang Pauling")
