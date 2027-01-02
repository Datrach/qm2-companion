"""Hàm sóng suy biến trong hố thế hai chiều"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.argv = sys.argv[:1]
from figure_style import *; import figure_style
from pathlib import Path
figure_style.RA=figure_style.RA/"ch1"
from ch04_schrodinger import *
def suy_bien():   # như bản gốc, dời cả hình sang trái 1,2 mm để góc phải của (d) không chạm mép
    W, H = 120, 48; fig = plt.figure(figsize=(W*MM, H*MM), layout="none"); x0 = 4.8
    for n, m, Lx, s in ((2, 1, 1, "(a)"), (1, 2, 1, "(b)"), (4, 1, 2, "(c)"), (2, 2, 2, "(d)")):
        w = 16.5*Lx; mat_3d(fig, [(x0-3)/W, 18/H, (w+6)/W, 30/H], n, m, Lx, zoom=1.08 if Lx == 1 else 1.18); ban_do(fig, [x0/W, 5/H, w/W, 16.5/H], n, m, Lx)
        fig.text((x0+w/2)/W, 45/H, rf"{s} $\psi_{{{n},{m}}}$", ha="center", va="center", fontsize=8.5); x0 += w+(4.6 if Lx == 1 else 5.)
    luu(fig, "fig2DDegen.pdf")
suy_bien()
