#11. Закодировать множество файлов в Base64 для передачи по сети.
#функция закодировать_файл(файл):
#    прочитать бинарные данные
#    закодировать в Base64
#    вернуть результат
# Реализовать многопроцессорные и многопоточные, сравнить время выполнения, вывести в консоль

import base64
import os
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def encode_file(file_path):
    # Чтение файла
    with open(file_path, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')

def create_files(count=5):
    # Тестовые файлы
    files = []
    for i in range(count):
        name = f'file_{i}.txt'
        with open(name, 'w') as f:
            f.write(f'test data {i}')
        files.append(name)
    return files

def main():
    files = create_files(5)

    # Последовательное выполнение
    start = time.time()
    results1 = [encode_file(f) for f in files]
    t1 = time.time() - start

    # Многопоточное выполнение
    start = time.time()
    with ThreadPoolExecutor() as executor:
        results2 = list(executor.map(encode_file, files))
    t2 = time.time() - start

    # Многопроцессорное выполнение
    start = time.time()
    with ProcessPoolExecutor() as executor:
        results3 = list(executor.map(encode_file, files))
    t3 = time.time() - start

    # Очистка созданных файлов
    for file in files:
        os.remove(file)

    # Вывод результатов
    print(f"Последовательный:   {t1} сек")
    print("-" * 50)
    print(f"Многопоточный:      {t2} сек")
    print("-" * 50)
    print(f"Многопроцессорный:  {t3} сек")

if __name__ == "__main__":
    main()

