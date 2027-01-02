import numpy as np
N = 3                                  # số nguyên tử trong mạch
A = -np.eye(N, k=1) - np.eye(N, k=-1)  # đơn vị t
w, v = np.linalg.eigh(A)               # cột k của v: vector riêng
print(np.round(w, 4))                  # [-1.4142  0.  1.4142]
print(np.round(v, 4))
