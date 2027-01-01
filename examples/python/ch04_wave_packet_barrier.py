import numpy as np
N, X = 4096, 200.0
x  = np.linspace(-X, X, N, endpoint=False);  dx = x[1] - x[0]
k  = 2*np.pi*np.fft.fftfreq(N, dx)
V0, L, k0, s, dt = 1.35, 1.6, 1.4, 5.0, 0.02
V  = np.where(abs(x) < L/2, V0, 0.0)
p  = np.exp(-(x + 25)**2/(4*s**2) + 1j*k0*x)
p  = p/np.sqrt(np.sum(abs(p)**2)*dx)
A, B = np.exp(-1j*V*dt), np.exp(-0.5j*k**2*dt)
for n in range(2000): p = np.fft.ifft(B*np.fft.fft(A*p))
print("T =", np.sum(abs(p[x > L/2])**2)*dx)
