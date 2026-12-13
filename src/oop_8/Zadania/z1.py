import math
import threading
import time

EPSILON = 1e-7
X_VALUES = [1.0, 4.0]

results = {}


def calculate_sin_series(x, epsilon):
    n = 0
    current_term = x
    total_sum = 0.0

    while True:
        if abs(current_term) < epsilon:
            break

        total_sum += current_term
        n += 1
        current_term *= -1 * (x ** 2) / ((2 * n) * (2 * n + 1))

    return total_sum, n


def thread_task(x, epsilon):
    start_time = time.time()

    calc_sum, iterations = calculate_sin_series(x, epsilon)

    math_val = math.sin(x)

    diff = abs(calc_sum - math_val)

    end_time = time.time()

    results[x] = {
        'calc': calc_sum,
        'math': math_val,
        'diff': diff,
        'iters': iterations,
        'time': end_time - start_time
    }


def main():
    print(f"Запуск вычислений для x = {X_VALUES}, точность = {EPSILON}\n")

    threads = []

    for x in X_VALUES:
        t = threading.Thread(target=thread_task, args=(x, EPSILON), name=f"Thread_x_{x}")
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"{'x':<5} | {'Сумма ряда':<15} | {'math.sin(x)':<15} | {'Погрешность':<15} | {'Итераций'}")

    for x in X_VALUES:
        res = results[x]
        print(f"{x:<5} | {res['calc']:<15.8f} | {res['math']:<15.8f} | {res['diff']:<15.2e} | {res['iters']}")


if __name__ == "__main__":
    main()