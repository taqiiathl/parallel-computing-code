import multiprocessing as mp
import time

def compute_sum(args):
    start, end = args
    total = 0
    for i in range(start, end):
        total += i * i
    return total

if __name__ == "__main__":
    n = 100000000
    num_processes = mp.cpu_count()
    chunk_size = n // num_processes
    ranges = [(i, min(i + chunk_size, n)) for i in range(0, n, chunk_size)]
    
    start_time = time.time()
    pool = mp.Pool(num_processes)
    results = pool.map(compute_sum, ranges)
    pool.close()
    pool.join()
    result = sum(results)
    end_time = time.time()

    print(f"Hasil: {result}")
    print(f"Waktu eksekusi paralel: {end_time - start_time:.4f} detik")
