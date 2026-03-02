import time

def compute_sum(start, end):
    total = 0
    for i in range(start, end):
        total += i * i  
    return total

start_time = time.time()
result = compute_sum(0, 100000000)
end_time = time.time()

print(f"Hasil: {result}")
print(f"Waktu eksekusi serial: {end_time - start_time:.4f} detik")
