import numpy as np
from scipy.linalg import eigh
Z, z = 2, np.array([1.45, 2.90])
# tích phân cơ bản của bài tập
I = lambda a, b: 32*np.pi**2*(1/(a**2*b**3) - 1/((a+b)**3*b**2)
                              - 1/((a+b)**2*b**3))
c = z**1.5/np.sqrt(np.pi)
S = np.array([[8*(p*q)**1.5/(p+q)**3 for q in z] for p in z])
T = np.array([[4*(p*q)**2.5/(p+q)**3 for q in z] for p in z])
V = np.array([[-4*Z*(p*q)**1.5/(p+q)**2 for q in z] for p in z])
H = T + V
J = np.array([[[[c[p]*c[q]*c[r]*c[s]*I(z[p]+z[q], z[r]+z[s])
                 for s in (0, 1)] for r in (0, 1)]
               for q in (0, 1)] for p in (0, 1)])
G = lambda P: (np.einsum('rs,pqrs->pq', P, J)
               - np.einsum('rs,psrq->pq', P, J)/2)
E = lambda P: np.sum(P*(2*H + G(P)))/2
D = lambda C: 2*np.outer(C[:, 0], C[:, 0])
P = np.array([[2., 0.], [0., 0.]])     # ban đầu C = (1, 0)
# mỗi vòng: giải FC = SC eps với F = H + G rồi tính lại P
for i in range(20): e, C = eigh(H + G(P), S); P = D(C)
print('C =', abs(C[:, 0]).round(4), ' eps =', e[0].round(4))
print('E toàn phần =', E(P).round(5), 'Ha =',
      (27.2114*E(P)).round(2), 'eV')
