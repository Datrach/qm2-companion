import numpy as np
z = np.array([1.45, 2.90])
p, q = np.meshgrid(z, z)
S = 8*(p*q)**1.5/(p + q)**3      # ma trận phủ sóng
lam, V = np.linalg.eigh(S)       # trị riêng, vector riêng
X = V/np.sqrt(lam)               # chia từng cột cho căn trị riêng
print(S.round(4), lam.round(4), X.round(4), sep='\n')
print((X.T @ S @ X).round(10))   # phải là ma trận đơn vị
