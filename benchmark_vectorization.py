"""
Vectorization vs Loop Benchmark

Author: Guanlin Shang
Institution: Tsinghua University
Date: 2026-02-23

Description:
    This script benchmarks the runtime difference between
    NumPy vectorized dot product and a pure Python loop implementation.

Experiment Design:
    - Test multiple vector sizes
    - Repeat multiple times for stability
    - Report average runtime
    - Plot runtime comparison

"""

import numpy as np
import time
import matplotlib.pyplot as plt


# ----------------------------
# Core functions
# ----------------------------

def vectorized_dot(a, b):
    return np.dot(a, b)


def loop_dot(a, b):
    result = 0.0
    for i in range(len(a)):
        result += a[i] * b[i]
    return result


# ----------------------------
# Benchmark function
# ----------------------------

def benchmark(size, repeats=5):
    np.random.seed(42)
    a = np.random.rand(size)
    b = np.random.rand(size)

    # Vectorized timing
    vec_times = []
    for _ in range(repeats):
        start = time.time()
        vectorized_dot(a, b)
        vec_times.append(time.time() - start)

    # Loop timing
    loop_times = []
    for _ in range(repeats):
        start = time.time()
        loop_dot(a, b)
        loop_times.append(time.time() - start)

    return np.mean(vec_times), np.mean(loop_times)


# ----------------------------
# Main experiment
# ----------------------------

def main():
    sizes = [10_000, 50_000, 100_000, 500_000, 1_000_000]

    vec_results = []
    loop_results = []

    print("Running benchmark...\n")

    for size in sizes:
        vec_time, loop_time = benchmark(size)
        vec_results.append(vec_time)
        loop_results.append(loop_time)

        print(f"Size: {size}")
        print(f"  Vectorized: {vec_time:.6f} s")
        print(f"  Loop:       {loop_time:.6f} s")
        print(f"  Speedup:    {loop_time / vec_time:.2f}x\n")

    # ----------------------------
    # Plot results
    # ----------------------------

    plt.figure()
    plt.plot(sizes, vec_results)
    plt.plot(sizes, loop_results)

    plt.xlabel("Vector Size")
    plt.ylabel("Time (seconds)")
    plt.title("Vectorization vs Loop Performance")
    plt.show()


if __name__ == "__main__":
    main()
    