from figure_style import *
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from skimage.measure import marching_cubes
from matplotlib.colors import LightSource
# Hàm 2s, 2p của carbon với điện tích hiệu dụng Slater Z* = 3,25; đơn vị a0
Z = 3.25
R = np.sqrt(Z**3/8/4/np.pi)
def s(x, y, z):  # 2s giống hydro
    r = np.sqrt(x*x+y*y+z*z); return R*(2-Z*r)*np.exp(-Z*r/2)/1.0
def p(i):
    return lambda x, y, z: R*Z*(x, y, z)[i]*np.exp(-Z*np.sqrt(x*x+y*y+z*z)/2)
px, py, pz = p(0), p(1), p(2)
q = np.sqrt
# dấu của 2s chọn sao cho thuỳ lớn hướng ra ngoài: phần đuôi của 2s âm nên dùng -2s
S = lambda *a: -s(*a)
LH = {"sp11": (q(1/2), q(1/2), 0, 0), "sp12": (q(1/2), -q(1/2), 0, 0),
      "sp21": (q(1/3), q(2/3), 0, 0), "sp22": (q(1/3), -q(1/6), q(1/2), 0), "sp23": (q(1/3), -q(1/6), -q(1/2), 0),
      "sp31": (.5, q(3)/2, 0, 0), "sp32": (.5, -q(1/12), 0, q(2/3)), "sp33": (.5, -q(1/12), q(1/2), -q(1/6)), "sp34": (.5, -q(1/12), -q(1/2), -q(1/6))}
def f(ten):
    a, b, c, d = LH[ten]; return lambda x, y, z: a*S(x, y, z)+b*px(x, y, z)+c*py(x, y, z)+d*pz(x, y, z)
def mat_cat(ten, ax=None):
    L = 3.2; u = np.linspace(-L, L, 401); U, V = np.meshgrid(u, u)
    g = f(ten); mp = ten == "sp32"            # sp3(2) nằm trong mặt xz
    W = g(U, 0*U, V) if mp else g(U, V, 0*U); M = .42
    own = ax is None
    if own: fig, ax = plt.subplots(figsize=(1.35, 1.35))
    ax.contourf(U, V, W, np.linspace(-M, M, 29), cmap=HAIDAU, extend="both", zorder=0)
    lv = np.array([.03, .08, .16, .28]); ax.contour(U, V, W, lv, colors=XANH, linewidths=.6); ax.contour(U, V, W, -lv[::-1], colors=DO, linewidths=.6, linestyles="--")
    ax.plot(0, 0, "o", color="k", ms=2); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(True); sp.set_color("#BBBBBB")
    ax.text(.95, .04, "$x$", transform=ax.transAxes, ha="right", fontsize=8); ax.text(.04, .95, "$z$" if mp else "$y$", transform=ax.transAxes, va="top", fontsize=8)
    if own: luu(fig, f"ch1/figHybrid/{ten}.pdf")
def mat(ax, g, muc, mau, L=3.6, n=64, al=1, mem=False):
    u = np.linspace(-L, L, n); X, Y, Zz = np.meshgrid(u, u, u, indexing="ij"); W = g(X, Y, Zz)
    for sg, m in ((1, mau), (-1, DON)):
        if (sg*W).max() <= muc: continue
        v, t, nm, _ = marching_cubes(sg*W, muc, spacing=(u[1]-u[0],)*3); v = v-L
        tri = v[t]; N = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]); N /= np.linalg.norm(N, axis=1)[:, None]+1e-12
        if (N*(nm[t].mean(1))).sum() < 0: N = -N
        l = np.array([-.4, -.7, .75]); l /= np.linalg.norm(l); sh = np.clip(np.abs(N@l), 0, 1)*.55+.45
        if mem:  # chiếu sáng một phía, không có vệt tối
            c = tri.mean(1); N = N*np.sign((N*(c-c.mean(0))).sum()); sh = .5+.5*(.5+.5*(N@l))**1.3
        rgb = np.array(matplotlib.colors.to_rgb(m)); col = np.clip(sh[:, None]*rgb+(sh[:, None]**12)*.25, 0, 1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=np.c_[col, np.full(len(col), al)], edgecolors="none", rasterized=True))
def khung3d(w=1.6, h=1.6, L=2.6, el=22, az=-62):
    fig = plt.figure(figsize=(w, h), layout="none"); ax = fig.add_axes([-.12, -.12, 1.24, 1.24], projection="3d")
    ax.set_axis_off(); ax.set_box_aspect((1, 1, 1)); ax.set(xlim=(-L, L), ylim=(-L, L), zlim=(-L, L)); ax.view_init(el, az); return fig, ax
def sp2_3d():
    for t in ("sp21", "sp22", "sp23"):
        fig, ax = khung3d(el=38); mat(ax, f(t), .1, "#1F6C9E"); luu(fig, f"ch1/figHybrid/{t}_3d.pdf", dpi=400)
def thuy(ax, e, w, mau, sang, zorder, dai=1.0, mu=4, luoi=False, tam=(0, 0, 0)):
    """Thuỳ lớn của hàm sqrt(w) s + sqrt(1-w) p theo hướng e. Khoảng cách từ hạt nhân đến mặt tỉ lệ với
    luỹ thừa bậc `mu` của phần góc, để thuỳ thon và nhìn ra khối. w = 0 cho một thuỳ của hàm p."""
    c0, c1 = np.sqrt(w), np.sqrt(3*(1-w)); tmax = np.arccos(max(-1, -c0/c1))
    th, ph = np.meshgrid(np.linspace(0, tmax, 60), np.linspace(0, 2*np.pi, 73), indexing="ij")
    r = dai*(np.clip(c0+c1*np.cos(th), 0, None)/(c0+c1))**mu
    e = np.asarray(e, float); e = e/np.linalg.norm(e); q = np.array([0, 0, 1.]) if abs(e[2]) < .9 else np.array([1., 0, 0])
    u = np.cross(q, e); u /= np.linalg.norm(u); v = np.cross(e, u)
    P = r[..., None]*(np.cos(th)[..., None]*e+np.sin(th)[..., None]*(np.cos(ph)[..., None]*u+np.sin(ph)[..., None]*v))+np.asarray(tam, float)
    A, B, C, D_ = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
    tri = np.concatenate([np.stack([A, B, C], -2).reshape(-1, 3, 3), np.stack([A, C, D_], -2).reshape(-1, 3, 3)])
    N = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]); dd = np.linalg.norm(N, axis=1); tri, N = tri[dd > 1e-9], N[dd > 1e-9]/dd[dd > 1e-9][:, None]
    if (N*(tri.mean(1)-tri.mean(1).mean(0))).sum() < 0: N = -N
    l, nua = sang
    # đi từ sắc đậm đến sắc rất nhạt của cùng một màu, để khối vẫn rõ sau khi đổi sang một mực in
    m = np.array(matplotlib.colors.to_rgb(mau)); dam = .72*m; nhat = .22*m+.78
    t = np.clip((N@l+.45)/1.45, 0, 1)**1.5; bong = .6*np.clip(N@nua, 0, 1)**30
    col = dam+(nhat-dam)*t[:, None]; col = np.clip(col+(1-col)*bong[:, None], 0, 1)
    ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolors=col, linewidths=.08, zorder=zorder, rasterized=True))
    if luoi:                                                            # kẻ lưới để không lẫn với hàm lai hoá
        for duong in [P[i] for i in range(8, 60, 8)]+[P[:, j] for j in range(0, 72, 8)]:
            nhin_thay = duong
            ax.plot(*nhin_thay.T, color="#777777", lw=.35, zorder=zorder+.2)
def tong_hop():
    """Ba kiểu lai hoá, mặt đẳng mức của từng hàm ở cùng một giá trị, mỗi hàm một màu, trong hệ trục x, y, z."""
    fig = plt.figure(figsize=(118/25.4, 45/25.4), layout="none"); cs = ["#1F6C9E", "#B5121B", "#9A9A9A", "#4A4A4A"]; q3 = 3**.5; D = 1.75; muc = .335; s8 = 8**.5/3
    v = np.radians([-62, 58, 178])
    H = ((np.array([[1, 0, 0], [-1, 0, 0]]), .5, "sp", "180°", (20, -62)),
         (np.array([[1, 0, 0], [-.5, q3/2, 0], [-.5, -q3/2, 0]]), 1/3, "sp$^2$", "120°", (34, -62)),
         (np.array([[0, 0, 1]]+[[s8*np.cos(t), s8*np.sin(t), -1/3] for t in v]), .25, "sp$^3$", "109,5°", (20, -62)))
    for i, (U, w, nh, goc, nhin) in enumerate(H):
        c = U*np.sqrt(1-w); assert np.allclose(w+c@c.T, np.eye(len(U))), nh
        ax, sang = o_hinh(fig, [i/3-.04, -.05, 1/3+.08, 1.09], nhin, 1.62, f=1.6)
        a, b = np.radians(nhin); nhin_ = np.array([np.cos(a)*np.cos(b), np.cos(a)*np.sin(b), np.sin(a)])
        cac = []
        for e, t in zip(np.eye(3), "xyz"):                                  # ba trục toạ độ, chung một tập với các thuỳ để che nhau đúng
            cac += [(thanh(m*e, (m+.1)*e, .011), "#000000") for m in np.arange(0, 1.85, .1)]+[(non(1.9*e, e, .055, .2), "#000000")]
            cac += [(thanh(-m*e, -(m+.09)*e, .009), XAM) for m in np.arange(.1, 1.5, .17)]
            ax.text(*(2.33*e), f"${t}$", fontsize=8.5, ha="center", va="center", zorder=60)
        if len(U) == 3:
            t = np.linspace(0, 2*np.pi, 120); ax.add_collection3d(Poly3DCollection([np.c_[1.75*np.cos(t), 1.75*np.sin(t), 0*t]], facecolors=(.6, .6, .6, .18), edgecolors=(.45, .45, .45, .8), linewidths=.5, zorder=1))
        if len(U) == 4:
            for m in range(4):
                for n in range(m): ax.plot(*np.c_[D*U[m], D*U[n]], color=XAM, lw=.55, ls=(0, (3, 2)), zorder=4)
        for k, e in enumerate(U):
            g = lambda x, y, z, e=e: np.maximum(np.sqrt(w)*S(x, y, z)+np.sqrt(1-w)*(e[0]*px(x, y, z)+e[1]*py(x, y, z)+e[2]*pz(x, y, z)), 0)
            u = np.linspace(-2.2, 2.2, 90); W = g(*np.meshgrid(u, u, u, indexing="ij")); P, t, _, _ = marching_cubes(W, muc, spacing=(u[1]-u[0],)*3)
            cac.append((P[t]-2.2, cs[k])); cac += [(thanh(m*e, (m+.1)*e, .016), cs[k]) for m in np.arange(0, D-.05, .1)]
        cac.append((cau((0, 0, 0), .07), "#000000")); khoi_chung(ax, cac, sang, zorder=10)
        fig.text((i+.5)/3, .02, f"{nh}: {goc}", ha="center", fontsize=8.5)
    luu(fig, "ch1/figHybrid/laihoa_tonghop.pdf", dpi=400)
def to_bong(tri, mau, sang):
    """Màu từng tam giác: đi từ sắc đậm đến sắc rất nhạt của cùng một màu theo hướng chiếu sáng."""
    N = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]); N /= np.linalg.norm(N, axis=1)[:, None]+1e-12
    l, nua = sang; N = N*np.where(N@nua < 0, -1, 1)[:, None]
    m = np.array(matplotlib.colors.to_rgb(mau)); dam = .72*m; nhat = .22*m+.78
    t = np.clip((N@l+.45)/1.45, 0, 1)**1.5; bong = .6*np.clip(N@nua, 0, 1)**30
    col = dam+(nhat-dam)*t[:, None]; return np.clip(col+(1-col)*bong[:, None], 0, 1)
def luoi_tam_giac(P):
    A, B, C, D_ = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
    return np.concatenate([np.stack([A, B, C], -2).reshape(-1, 3, 3), np.stack([A, C, D_], -2).reshape(-1, 3, 3)])
def cau(c, r):
    th, ph = np.meshgrid(np.linspace(0, np.pi, 17), np.linspace(0, 2*np.pi, 29), indexing="ij")
    return luoi_tam_giac(np.asarray(c)+r*np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)], -1))
def thanh(a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float); e = (b-a)/np.linalg.norm(b-a); q_ = np.array([0, 0, 1.]) if abs(e[2]) < .9 else np.array([1., 0, 0])
    u = np.cross(q_, e); u /= np.linalg.norm(u); v = np.cross(e, u)
    t, ph = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 2*np.pi, 13), indexing="ij")
    return luoi_tam_giac(a+t[..., None]*(b-a)+r*(np.cos(ph)[..., None]*u+np.sin(ph)[..., None]*v))
def non(a, e, r, h):
    """Mũi tên hình nón, đáy tại a, hướng e."""
    a, e = np.asarray(a, float), np.asarray(e, float); q_ = np.array([0, 0, 1.]) if abs(e[2]) < .9 else np.array([1., 0, 0])
    u = np.cross(q_, e); u /= np.linalg.norm(u); v = np.cross(e, u); ph = np.linspace(0, 2*np.pi, 17); d = a+r*(np.cos(ph)[:, None]*u+np.sin(ph)[:, None]*v)
    return np.array([[d[k], d[k+1], a+h*e] for k in range(16)]+[[d[k], d[k+1], a] for k in range(16)])
def o_hinh(fig, khung, nhin, L, f=.5):
    ax = fig.add_axes(khung, projection="3d", computed_zorder=False); ax.set_axis_off(); ax.patch.set_visible(False)
    ax.set(xlim=(-L, L), ylim=(-L, L), zlim=(-L, L)); ax.set_box_aspect((1, 1, 1)); ax.set_proj_type("persp", focal_length=f); ax.view_init(*nhin)
    a, b = np.radians(nhin); v = np.array([np.cos(a)*np.cos(b), np.cos(a)*np.sin(b), np.sin(a)])
    phai = np.array([-np.sin(b), np.cos(b), 0]); tren = np.cross(v, phai)
    l = .55*v-.55*phai+.65*tren; l /= np.linalg.norm(l); nua = l+v
    return ax, (l, nua/np.linalg.norm(nua))
def khoi_chung(ax, cac, sang, zorder=5, trong_suot=()):
    """Mọi khối trong một tập tam giác chung để thứ tự trước sau đúng."""
    tri = np.concatenate([t for t, _ in cac]); col = np.concatenate([to_bong(t, m, sang) for t, m in cac])
    mo = np.concatenate([np.full(len(t), trong_suot[k] if k < len(trong_suot) else 1.) for k, (t, _) in enumerate(cac)])
    col = np.c_[col, mo]; vien = np.c_[col[:, :3], np.where(mo < 1, 0, 1)]
    ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolors=vien, linewidths=.08, antialiaseds=False, zorder=zorder, rasterized=True))
def kim_cuong_graphene():
    fig = plt.figure(figsize=(116/25.4, 56/25.4), layout="none"); xam, xanh, doi = "#6E6E6E", "#1F6C9E", "#9A9A9A"
    # kim cương: ô lập phương, cạnh 3,567 Å; tô xanh một tứ diện gồm một nguyên tử và bốn láng giềng
    goc_ = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    mat_ = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
    trong = [(.25, .25, .25), (.75, .75, .25), (.75, .25, .75), (.25, .75, .75)]
    A = np.array(goc_+mat_+trong, float)-.5; tam = np.array(trong[0])-.5
    lk = [(i, j) for i in range(14, 18) for j in range(14) if abs(np.linalg.norm(A[i]-A[j])-3**.5/4) < 1e-6]
    assert len(lk) == 16
    td = [j for i, j in lk if i == 14]
    ax, sang = o_hinh(fig, [-.04, -.04, .50, 1.13], (17, -66), .56)
    for i, a in enumerate(goc_):
        for b in goc_[i+1:]:
            if sum(x != y for x, y in zip(a, b)) == 1: ax.plot(*np.c_[np.array(a)-.5, np.array(b)-.5], color=XAM, lw=.5, zorder=1)
    cac = [(cau(a, .055), xanh if (i == 14 or i in td) else xam) for i, a in enumerate(A)]
    cac += [(thanh(A[i], A[j], .016), xanh if i == 14 else doi) for i, j in lk]
    khoi_chung(ax, cac, sang)
    # graphene: mạng lục giác phẳng, liên kết C–C 1,42 Å
    a1, a2 = np.array([3**.5, 0]), np.array([3**.5/2, 1.5]); P = []
    for m in range(-5, 6):
        for n in range(-4, 5):
            for d in ((0, 0), (0, 1)):
                r = m*a1+n*a2+d
                r = r-(3**.5/2, .5)                                   # tâm một vòng sáu cạnh đặt ở gốc
                if abs(r[0]) <= 3.6 and abs(r[1]) <= 2.6: P.append((r[0], r[1], 0))
    P = np.array(P); cap = [(i, j) for i in range(len(P)) for j in range(i) if abs(np.linalg.norm(P[i]-P[j])-1) < 1e-6]
    bac = np.bincount(np.array(cap).ravel(), minlength=len(P)); giu = np.flatnonzero(bac >= 2); P = P[giu]
    cap = [(i, j) for i in range(len(P)) for j in range(i) if abs(np.linalg.norm(P[i]-P[j])-1) < 1e-6]
    ax, sang = o_hinh(fig, [.44, -.12, .60, 1.30], (31, -78), 2.85)
    vong = [i for i, a in enumerate(P) if np.linalg.norm(a-(0, 0, 0)) < 1.01]
    assert len(vong) == 6, len(vong)
    cac = [(cau(a, .2), xanh if i in vong else xam) for i, a in enumerate(P)]+[(thanh(P[i], P[j], .065), doi) for i, j in cap]
    khoi_chung(ax, cac, sang)
    for i in sorted(vong, key=lambda i: P[i]@np.array([np.cos(np.radians(-78)), np.sin(np.radians(-78)), 0])):
        for dau in (-1, 1): thuy(ax, (0, 0, dau), 0, "#B5121B", sang, 20 if dau > 0 else 2, dai=.9, mu=6, tam=P[i])
    fig.text(.23, .02, "(a) kim cương: sp$^3$", ha="center", fontsize=8.5); fig.text(.74, .02, "(b) graphene: sp$^2$ và p$_z$", ha="center", fontsize=8.5)
    luu(fig, "ch1/figHybrid/kim_cuong_graphene.pdf", dpi=400)
def goc_lien_ket():
    """Hình mới: góc giữa hai hàm lai hoá theo tỉ phần s."""
    fig, ax = plt.subplots(figsize=(2.55, 1.75)); w = np.linspace(.001, .5, 400); ax.plot(100*w, np.degrees(np.arccos(-w/(1-w))), color=XANH)
    for a, t, dx, dy, ha in ((180, "sp", -1.5, -3, "right"), (120, "sp$^2$", -1.3, 5, "right"), (109.471, "sp$^3$ (CH$_4$)", -1.5, 6, "right")):
        c = -np.cos(np.radians(a)); x = 100*c/(1+c); ax.plot(x, a, "o", color=XANH, ms=5); ax.text(x+dx, a+dy, t, ha=ha, fontsize=7.5)
    for a, t, dx, dy in ((104.5, "H$_2$O", 1.2, -9), (92.1, "H$_2$S", 1.4, -8.5)):
        c = -np.cos(np.radians(a)); x = 100*c/(1+c); ax.plot(x, a, "s", color=DO, ms=4.5); ax.text(x+dx, a+dy, t, fontsize=7.5, color=DO)
    ax.set(xlim=(0, 53), ylim=(82, 186), xlabel="Tỉ phần s trong mỗi hàm lai hoá (%)", ylabel="Góc giữa hai hàm (độ)"); ax.set_yticks([90, 120, 150, 180]); luu(fig, "ch1/figHybrid/goc_lai_hoa.pdf")
if __name__ == "__main__":
    # kiểm tính trực chuẩn của các hệ số
    for ds in (["sp11", "sp12"], ["sp21", "sp22", "sp23"], ["sp31", "sp32", "sp33", "sp34"]):
        A = np.array([LH[t] for t in ds]); assert np.allclose(A@A.T, np.eye(len(ds)))
    for t in LH: mat_cat(t)
    sp2_3d(); tong_hop(); goc_lien_ket(); kim_cuong_graphene()
