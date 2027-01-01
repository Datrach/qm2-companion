# Chương 5: hàm bán kính của hydrogen với genlaguerre, đơn vị a0
import numpy as np
from math import factorial
from scipy.special import genlaguerre
from scipy.integrate import quad
def R(n, l):
    N = np.sqrt((2/n)**3*factorial(n - l - 1)/(2*n*factorial(n + l)))
    L = genlaguerre(n - l - 1, 2*l + 1)
    return lambda r: N*np.exp(-r/n)*(2*r/n)**l*L(2*r/n)
r = np.linspace(1e-3, 150, 200001)
for n, l in ((1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2), (5, 1)):
    f = R(n, l); tich = quad(lambda r: (f(r)*r)**2, 0, 60*n, limit=400)[0]; tb = quad(lambda r: f(r)**2*r**3, 0, 60*n, limit=400)[0]
    print(f"n={n} l={l}: tích phân {tich:.6f}, số điểm bằng không {np.sum(np.diff(np.sign(f(r[r < 12*n]))) != 0)} (n-l-1 = {n-l-1}), <r> = {tb:.4f} a0")
