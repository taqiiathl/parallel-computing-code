import numpy as np
import multiprocessing as mp
import time

def multiply_row(args):
    i, A_row, B = args
    return np.dot(A_row, B)

if __name__ == "__main__":
    N = 1000
    A = np.random.rand(N, N)
    B = np.random.rand(N, N)

    start = time.time()
    pool = mp.Pool(mp.cpu_count())
    result = pool.map(multiply_row, [(i, A[i, :], B) for i in range(N)])
    pool.close()
    pool.join()
    C = np.array(result)
    end = time.time()

    print(f"Waktu eksekusi paralel: {end - start:.4f} detik")
    print(f"Ukuran matriks hasil: {C.shape}")
