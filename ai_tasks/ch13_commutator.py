import sympy as sp
x, hbar = sp.symbols('x hbar', real=True)
f = sp.Function('psi')(x)
p = lambda g: -sp.I*hbar*sp.diff(g, x)
comm = x*p(f) - p(x*f)
print(sp.simplify(comm))  # I*hbar*psi(x)
