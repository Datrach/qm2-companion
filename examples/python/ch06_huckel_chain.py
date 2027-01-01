import numpy as np
N = 3                                  # so nguyen tu trong mach
A = -np.eye(N, k=1) - np.eye(N, k=-1)  # don vi t
w, v = np.linalg.eigh(A)               # v[:, k]: vector rieng thu k
print(np.round(w, 4))                  # [-1.4142  0.  1.4142]
print(np.round(v, 4))
