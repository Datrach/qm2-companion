# Chương 13: mất kết hợp của một qubit bằng QuTiP
# Không chạy được trên trang Python trong trình duyệt. Ở đó hãy dùng ch13_dephasing.py, chỉ cần NumPy và SciPy.
try: import numpy as np, qutip as qt
except Exception: print("Trang này không có QuTiP. Hãy chạy ch13_dephasing.py, hoặc dùng Google Colab sau khi chạy !pip install qutip.")
else:
    g = 1.; t = np.linspace(0, 3, 7); psi = (qt.basis(2, 0) + qt.basis(2, 1)).unit()
    kq = qt.mesolve(0*qt.sigmaz(), qt.ket2dm(psi), t, [np.sqrt(g/2)*qt.sigmaz()])
    print("|rho01|      ", np.round([abs(r[0, 1]) for r in kq.states], 4)); print("0,5 e^(-g t) ", np.round(.5*np.exp(-g*t), 4)); print("rho00        ", np.round([r[0, 0].real for r in kq.states], 4))
