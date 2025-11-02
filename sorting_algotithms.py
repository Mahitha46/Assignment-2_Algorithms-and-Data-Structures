import time
import random
import tracemalloc
import matplotlib.pyplot as plt
import pandas as pd

# -----------------------------
# Algorithm Implementations
# -----------------------------

def merge_sort(arr):
    """Recursive Merge Sort"""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort_iterative_first_pivot(arr):
    """Iterative Quick Sort using first element as pivot"""
    a = arr.copy()
    stack = [(0, len(a) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = a[lo]
        i, j = lo, hi
        while i < j:
            while i < j and a[j] > pivot:
                j -= 1
            if i < j:
                a[i] = a[j]
                i += 1
            while i < j and a[i] <= pivot:
                i += 1
            if i < j:
                a[j] = a[i]
                j -= 1
        a[i] = pivot
        p = i
        # push smaller partition last to limit stack depth
        if (p - 1 - lo) > (hi - (p + 1)):
            stack.append((lo, p - 1))
            stack.append((p + 1, hi))
        else:
            stack.append((p + 1, hi))
            stack.append((lo, p - 1))
    return a


# -----------------------------
# Performance Measurement
# -----------------------------

def measure_sort(func, arr):
    """Measure runtime and peak memory usage of a sorting function."""
    tracemalloc.start()
    t0 = time.perf_counter()
    func(arr.copy())
    t1 = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    elapsed = t1 - t0
    return elapsed, peak / 1024.0  # bytes → KB


# -----------------------------
# Experiment Configuration
# -----------------------------

sizes = [200, 600, 1500, 3000, 6000]
algorithms = [
    ("MergeSort", merge_sort),
    ("QuickSort_FirstPivot_Iterative", quick_sort_iterative_first_pivot)
]
input_types = ["random", "sorted", "reverse"]

random.seed(42)
results = []


# -----------------------------
# Run Experiments
# -----------------------------

print("\n=== Running Sorting Performance Comparison ===\n")

for n in sizes:
    base = [random.randint(0, n * 10) for _ in range(n)]
    inputs = {
        "random": base,
        "sorted": sorted(base),
        "reverse": sorted(base, reverse=True)
    }
    summary = []
    for inp_type, arr in inputs.items():
        for name, func in algorithms:
            elapsed, mem_kb = measure_sort(func, arr)
            results.append({
                "algorithm": name,
                "input_type": inp_type,
                "n": n,
                "time_s": elapsed,
                "mem_kb": mem_kb
            })
            summary.append((name, inp_type, elapsed, mem_kb))

    # Print summarized info for this n
    print(f"Data size n = {n}")
    for name, inp_type, elapsed, mem_kb in summary:
        print(f"  {name:<30} | {inp_type:<7} | Time: {elapsed:.5f}s | Mem: {mem_kb:.1f} KB")
    print("-" * 70)

# Save results to CSV
df = pd.DataFrame(results)
df.to_csv("results.csv", index=False)
print("\n Results saved to results.csv")


# -----------------------------
# Plot and Save Performance Graphs
# -----------------------------

for inp_type in input_types:
    subset = df[df["input_type"] == inp_type]
    plt.figure(figsize=(6, 4))
    for alg in df["algorithm"].unique():
        sub_alg = subset[subset["algorithm"] == alg]
        plt.plot(sub_alg["n"], sub_alg["time_s"], marker='o', label=alg)
    plt.title(f"Execution Time vs n ({inp_type} input)")
    plt.xlabel("Array size (n)")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"time_vs_n_{inp_type}.png")
    plt.close()

print("Performance plots saved: time_vs_n_random.png, time_vs_n_sorted.png, time_vs_n_reverse.png")
print("Experiment complete.\n")
