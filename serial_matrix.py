import numpy as np
import time

# Perkalian matriks secara serial
N = 1000
A = np.random.rand(N, N)
B = np.random.rand(N, N)

start = time.time()
C = np.dot(A, B)
end = time.time()

print(f"Waktu eksekusi serial: {end - start:.4f} detik")
print(f"Ukuran matriks hasil: {C.shape}")
