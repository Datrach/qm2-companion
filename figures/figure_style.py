"""Kiểu chung cho các hình vẽ bằng Python của sách Cơ học lượng tử, bản tái bản.
Màu và phông trùng với template (TeX Gyre Pagella, lammau, nauda, xanhreu)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

XANH, NAU, LUC, DO, XAM = "#004878", "#8C3C14", "#1E643C", "#B5382A", "#6B6B6B"
XANHN, DON = "#BFD6E6", "#F0C9C0"          # xanh nhạt, đỏ nhạt để tô vùng
MAU = [XANH, DO, LUC, "#B8860B", XAM]
RONG = 4.72                                  # bề rộng vùng chữ, 120 mm
NHO = .67                                    # hình nhỏ, theo góp ý của tác giả 29/12/2026: thu 2/3, giữ cỡ chữ
RA = Path(__file__).resolve().parent.parent / "fig"

for d in ("/usr/share/texmf/fonts/opentype/public/tex-gyre", "/usr/local/texlive", "/Library/TeX/Root/texmf-dist/fonts/opentype/public/tex-gyre"):
    if d.endswith("tex-gyre") and Path(d).is_dir():
        for f in [*Path(d).glob("texgyrepagella-*.otf"), *Path(d).glob("texgyreheroscn-*.otf")]:
            fm.fontManager.addfont(str(f))
P = "TeX Gyre Pagella"
plt.rcParams.update({
    "font.family": P, "font.size": 8.5, "axes.labelsize": 8.5, "axes.titlesize": 8.5,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "mathtext.fontset": "custom", "mathtext.rm": P, "mathtext.it": P + ":italic",
    "mathtext.bf": P + ":bold", "mathtext.fallback": "stix",
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.7,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 2.8, "ytick.major.size": 2.8,
    "lines.linewidth": 1.4, "legend.frameon": False, "legend.handlelength": 1.8,
    "pdf.fonttype": 3, "savefig.dpi": 300, "figure.constrained_layout.use": True,
    "axes.prop_cycle": matplotlib.cycler(color=MAU), "axes.unicode_minus": True})
HAIDAU = LinearSegmentedColormap.from_list("haidau", ["#7A1F12", DO, "#E9A999", "#FFFFFF", "#9CC0D8", "#1F6C9E", "#00304F"], 512)
MOTDAU = LinearSegmentedColormap.from_list("motdau", ["#FFFFFF", "#CFE1EC", "#7FB0CE", "#1F6C9E", "#00304F"], 512)

def so(x, n=1):
    """Số thập phân theo cách viết Việt Nam."""
    return f"{x:.{n}f}".replace(".", ",").replace("-", "−")

def phay(ax, truc="xy", n=1):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: so(v, n))
    if "x" in truc: ax.xaxis.set_major_formatter(f)
    if "y" in truc: ax.yaxis.set_major_formatter(f)

def chu(ax, s, x=-0.02, y=1.04, **k):
    ax.text(x, y, s, transform=ax.transAxes, ha=k.pop("ha", "right"), va="bottom", **k)

def truc(ax, xl="", yl="", dau=True):
    """Trục có mũi tên, không vạch chia, dùng cho hình minh hoạ định tính."""
    ax.set_xticks([]); ax.set_yticks([])
    if dau:
        ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform() if ax.spines["bottom"].get_position() == ("data", 0) else ax.transAxes, clip_on=False, ms=3.5)
        ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform() if ax.spines["left"].get_position() == ("data", 0) else ax.transAxes, clip_on=False, ms=3.5)
    ax.set_xlabel(xl, loc="right", labelpad=2); ax.set_ylabel(yl, loc="top", rotation=0, labelpad=4)

def luu(fig, ten, **k):
    p = RA / ten; p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p, **k); plt.close(fig); print(p.relative_to(RA))
