import time

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

numbers = [35, 34, 36, 33, 35, 34, 36, 33]

start = time.time()
results = [fibonacci(n) for n in numbers]
end = time.time()

print(f"Hasil: {results}")
print(f"Waktu eksekusi serial: {end - start:.4f} detik")
