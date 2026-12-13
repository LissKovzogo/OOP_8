import sys
import os
import math
import pytest
import threading
from unittest.mock import patch

from oop_8.Zadania.z1 import calculate_sin_series, thread_task, results, EPSILON, X_VALUES


def test_calculate_sin_series_x1():
    calc_sum, iterations = calculate_sin_series(1.0, 1e-7)
    expected = math.sin(1.0)

    assert abs(calc_sum - expected) < 1e-6
    assert iterations > 0


def test_calculate_sin_series_x4():
    calc_sum, iterations = calculate_sin_series(4.0, 1e-7)
    expected = math.sin(4.0)

    assert abs(calc_sum - expected) < 1e-6
    assert iterations > 0


def test_calculate_sin_series_zero():
    calc_sum, iterations = calculate_sin_series(0.0, 1e-7)
    assert calc_sum == 0.0
    assert iterations == 0


def test_calculate_sin_series_precision():
    x = 2.0
    calc_sum, iterations = calculate_sin_series(x, 1e-7)

    n = iterations
    last_term = ((-1) ** n * x ** (2 * n + 1)) / math.factorial(2 * n + 1)

    assert abs(last_term) < 1e-7


@patch('builtins.print')
def test_thread_task_output(mock_print):
    results.clear()

    x = 1.0
    thread_task(x, 1e-7)

    assert x in results
    res = results[x]

    assert 'calc' in res
    assert 'math' in res
    assert 'diff' in res
    assert 'iters' in res

    assert abs(res['diff']) < 1e-6


def test_threading_parallel_execution():
    results.clear()
    threads = []

    for x in [1.0, 4.0]:
        t = threading.Thread(target=thread_task, args=(x, 1e-7))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    assert 1.0 in results
    assert 4.0 in results
    assert results[1.0]['iters'] > 0
    assert results[4.0]['iters'] > 0


def test_threads_are_daemon_safe():
    initial_count = threading.active_count()

    results.clear()
    threads = []
    for x in [1.0, 4.0]:
        t = threading.Thread(target=thread_task, args=(x, 1e-7))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    assert threading.active_count() == initial_count