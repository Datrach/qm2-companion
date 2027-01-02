"""Hình của chương 10, 11 vẽ mới hoặc vẽ lại"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
import json, re
from figure_style import *
import figure_style
from pathlib import Path
from matplotlib.patches import FancyArrowPatch, Circle, FancyBboxPatch
DAY = Path(__file__).resolve().parent
figure_style.RA = figure_style.RA/"ch1"
MM = 1/25.4

def figLienKet():
    """Năng lượng liên kết trên mỗi nucleon, AME2020 (ba.json: với mỗi A lấy hạt nhân liên kết chặt nhất)."""
    D = {int(a): v for a, v in json.load(open(DAY/"ba.json")).items() if int(a) <= 240}
    A = [1]+sorted(D); B = [0]+[D[a][1] for a in sorted(D)]
    fig, ax = plt.subplots(figsize=(100*MM, 52*MM))
    ax.plot(A, B, c=XANH, lw=1.2)
    for a, s, x, y, ha, va in ((2, r"$^{2}$H", 9, 1.1, "left", "center"), (4, r"$^{4}$He", 17, 5.1, "left", "center"), (12, r"$^{12}$C", 24, 6.6, "left", "center"), (16, r"$^{16}$O", 16, 8.45, "center", "bottom"), (56, r"$^{56}$Fe", 56, 9.15, "center", "bottom"), (238, r"$^{238}$U", 236, 7.95, "center", "bottom")):
        b = D[a][1]; ax.plot(a, b, "o", c=DO, ms=3.6, zorder=4)
        if a in (4, 12): ax.plot([a, x-1], [b, y], c=XAM, lw=.6, zorder=3)
        ax.text(x, y, s, ha=ha, va=va, fontsize=8.5)
    for p, q, t, x, y, ha in (((46, 4.3), (62, 7.9), "hợp hạch\ntoả năng lượng", 50, 4.1, "center"), ((232, 5.3), (128, 7.5), "phân hạch\ntoả năng lượng", 190, 5.0, "center")):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=10, color=NAU, lw=1.5, shrinkA=0, shrinkB=0))
        ax.text(x, y, t, ha=ha, va="top", fontsize=8.5, color=NAU)
    ax.set_xlim(0, 246); ax.set_ylim(0, 9.9); ax.set_yticks(range(0, 10, 2)); ax.set_xticks([1, 50, 100, 150, 200, 240])
    ax.set_xlabel("số khối $A$"); ax.set_ylabel("năng lượng liên kết trên\nmỗi nucleon (MeV)")
    luu(fig, "figLienKet.pdf")

def figEprDo():
    """Sơ đồ lập luận EPR: hai phép đo loại trừ nhau ở hạt 1, hai điều biết chắc về hạt 2."""
    from matplotlib.patches import Rectangle
    fig, A = plt.subplots(2, 1, figsize=(114*MM, 50*MM))
    def mt(ax, p, q, c, lw=1.3, ms=9, k="-|>"): ax.add_patch(FancyArrowPatch(p, q, arrowstyle=k, mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, zorder=3))
    for i, ax in enumerate(A):
        ax.set_xlim(0, 114); ax.set_ylim(-9, 14); ax.set_aspect("equal"); ax.axis("off")
        c = (XANH, DO)[i]; ax.text(0, 11.5, ("(a)", "(b)")[i], ha="left", va="center", fontsize=8.5)
        ax.add_patch(Rectangle((0, -4.5), 26, 9, fc="#DCE9F2" if i == 0 else "#F7E3DF", ec=c, lw=.9))
        ax.text(13, 0, ("đo động lượng,\nđược $p$", "đo vị trí,\nđược $x$")[i], ha="center", va="center", fontsize=8, linespacing=1.15)
        for x, t in ((36, "1"), (78, "2")):
            ax.add_patch(Circle((x, 0), 2.5, fc="w", ec="k", lw=1, zorder=4)); ax.text(x, -.15, t, ha="center", va="center", fontsize=8, zorder=5)
        ax.text(89, 0, ("động lượng\nchắc chắn là $-p$", "vị trí chắc chắn\nlà $x+x_0$")[i], ha="left", va="center", fontsize=8, color=c, linespacing=1.15)
        if i == 0:
            mt(ax, (33.2, 0), (27, 0), c); ax.text(36, 4.2, "hạt 1", ha="center", va="bottom", fontsize=8)
            mt(ax, (80.8, 0), (87, 0), c); ax.text(78, 4.2, "hạt 2", ha="center", va="bottom", fontsize=8)
            ax.add_patch(Circle((57, 0), 3, fc="#F3E6C8", ec="k", lw=1)); ax.text(57, 0, "S", ha="center", va="center", fontsize=8.5)
        else:
            mt(ax, (36, 5.6), (78, 5.6), "k", .9, 7, "<|-|>"); ax.text(57, 6.6, "$x_0$", ha="center", va="bottom", fontsize=8.5)
            for x in (36, 78): ax.plot([x, x], [3.3, 7.2], c="k", lw=.7)
            ax.add_patch(Circle((57, 0), 3, fc="#F3E6C8", ec="k", lw=1)); ax.text(57, 0, "S", ha="center", va="center", fontsize=8.5)
    luu(fig, "figEprDo.pdf")

def cu(tep, *ham):
    """Chạy lại nguyên vẹn một hàm của kịch bản cũ sau khi đã sửa số liệu trong ch10_element_data.csv (Ca: 0,0246 eV)."""
    s = (DAY.parents[0]/tep).read_text().replace("assert len(E_) == 118", "")
    s = re.sub(r"(?m)^E_ = .*$", "E_ = {}", s)
    g = dict(__name__="cu", __file__=str(DAY.parents[0]/tep)); rc = plt.rcParams.copy()
    exec(compile(s, tep, "exec"), g); g["luu"] = lambda f, t, **k: luu(f, t.replace("ch1/", ""), **k)
    for h in ham: g[h]()
    plt.rcParams.update(rc)

if __name__ == "__main__":
    figLienKet()
    cu("ch10_periodic_table.py", "tabPeriodicTableElAff")
    cu("ch10_figures.py", "figAtomicRadiiPlot")
    figEprDo()
