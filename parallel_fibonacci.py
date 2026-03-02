import multiprocessing as mp
import time

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

if __name__ == "__main__":
    numbers = [35, 34, 36, 33, 35, 34, 36, 33]
    
    start = time.time()
    pool = mp.Pool(mp.cpu_count())
    results = pool.map(fibonacci, numbers)
    pool.close()
    pool.join()
    end = time.time()

    print(f"Hasil: {results}")
    print(f"Waktu eksekusi paralel: {end - start:.4f} detik")
