# Chương 7: cộng l = 1 và s = 1/2 bằng SymPy
from sympy import S, sqrt, simplify
from sympy.physics.quantum.cg import CG
l, s = S(1), S(1)/2; ms = [(a, b) for a in (1, 0, -1) for b in (s, -s)]; tong = 0; so = 0
for j in (S(3)/2, S(1)/2):
    for k in range(int(2*j) + 1):
        m = j - k; c = {(a, b): CG(l, a, s, b, j, m).doit() for a, b in ms}; so += 1
        # L.S tác dụng lên |ml, ms>: ml ms và (L+ S- + L- S+)/2
        LS = 0
        for (a, b), x in c.items():
            LS += x*x*a*b
            for d in (1, -1):
                if (a + d, b - d) in c: LS += x*c[(a + d, b - d)]*sqrt(l*(l + 1) - a*(a + d))*sqrt(s*(s + 1) - b*(b - d))/2
        tong += LS
        print(f"j={j} m={m}:", {str(k): str(v) for k, v in c.items() if v != 0}, "tổng bình phương", sum(x*x for x in c.values()), " L.S =", simplify(LS))
print("số trạng thái", len(ms), "và", so, "; tổng L.S =", simplify(tong))
