# 2. Найти все простые числа в заданном диапазоне для криптографического анализа.
# функция найти_простые_числа(начало, конец):
#     простые = []
#     для числа от начало до конец:
#        если число_простое(число):
#            добавить число в простые
#     вернуть простые
# Реализовать многопроцессорные и многопоточные, сравнить время выполнения, вывести в консоль

import math
import time
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def is_prime(n): # Простое число
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Реализуем метод пробного деления в криптографии для проверки простоты
    limit = int(math.sqrt(n)) + 1
    for i in range(3, limit, 2):
        if n % i == 0:
            return False
    return True

def find_primes_sequential(start, end):  # Последовательное выполнение
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

def find_primes_threading(start, end, num_threads=4): # Многопоточное выполнение
    primes = []
    primes_lock = threading.Lock()

    def worker(chunk_start, chunk_end):
        local_primes = []
        for num in range(chunk_start, chunk_end + 1):
            if is_prime(num):
                local_primes.append(num)

        with primes_lock:
            primes.extend(local_primes)
    chunk_size = (end - start + 1) // num_threads
    threads = []

    for i in range(num_threads):
        chunk_start = start + i * chunk_size
        chunk_end = chunk_start + chunk_size - 1
        if i == num_threads - 1:
            chunk_end = end
        thread = threading.Thread(target=worker, args=(chunk_start, chunk_end))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    return sorted(primes)

def find_primes_multiprocessing(start, end, num_processes=4): # Многопроцессорное выполнение
    with multiprocessing.Pool(processes=num_processes) as pool:
        numbers = list(range(start, end + 1))
        results = pool.map(is_prime, numbers)
        primes = [numbers[i] for i, is_prime_flag in enumerate(results) if is_prime_flag]
    return primes

def benchmark_methods(start, end):
    methods = [
        ("Последовательный", find_primes_sequential),
        ("Многопоточный", lambda s, e: find_primes_threading(s, e, 4)),
        ("Многопроцессорный", lambda s, e: find_primes_multiprocessing(s, e, 4)),
    ]

    print(f"Поиск простых чисел в диапазоне от {start} до {end}")

    results = {}
    for name, method in methods:
        start_time = time.time()
        primes = method(start, end)
        end_time = time.time()

        execution_time = end_time - start_time
        results[name] = {
            'time': execution_time,
            'count': len(primes),
            'primes': primes
        }

        print(f"{name}:")
        print(f"   Время: {execution_time:.4f} секунд")
        print(f"   Найдено простых чисел: {len(primes)}")
        print(f"   Список всех простых чисел:: {primes}")

if __name__ == "__main__":# Ввод диапазона
    test = [
        (1, 100),
        (1, 10),
    ]

    for start, end in test:
        benchmark_methods(start, end)
        print("\n")


