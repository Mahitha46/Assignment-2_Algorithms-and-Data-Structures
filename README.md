# Assignment 2: Analyzing and Implementing Divide-and-Conquer Algorithms

This project explores **divide-and-conquer algorithms** by analyzing and implementing two classic sorting methods: **Merge Sort** and **Quick Sort (First Pivot, Iterative)**.

The assignment involves:
- Performing asymptotic analysis using Big-O, Big-Ω, and Big-Θ notation.
- Solving recurrence relations via the **substitution**, **recursion-tree**, and **master** methods.
- Implementing the algorithms in **Python**.
- Comparing their performance on different datasets (sorted, reverse-sorted, and random).
- Discussing the practical implications of theoretical vs. empirical results.

Algorithms Implemented

### **1. Merge Sort**
- **Approach:** Divide the array into halves, sort recursively, and merge.
- **Recurrence:**  
  \( T(n) = 2T(n/2) + O(n) \)
- **Time Complexity:**
  - Best / Average / Worst: **Θ(n log n)**
- **Space Complexity:** O(n)
- **Notes:** Stable sort; consistent performance across data types.

### **2. Quick Sort (Iterative, First Pivot)**
- **Approach:** Select the first element as pivot, partition array, and sort subarrays iteratively.
- **Recurrence (Average Case):**  
  \( T(n) = 2T(n/2) + O(n) \)
- **Time Complexity:**
  - Best: Ω(n log n)
  - Average: Θ(n log n)
  - Worst: O(n²)
- **Space Complexity:** O(log n)
- **Notes:** In-place sort; fast for random data but poor for already sorted inputs.
  
Experiments were run using input sizes `[200, 600, 1500, 3000, 6000]` on three dataset types:
- Random
- Sorted
- Reverse Sorted

Performance metrics include:
- **Execution Time (seconds)**
- **Memory Usage (KB)**

  ### Observations
- Merge Sort remained consistent across all input types.  
- Quick Sort performed fastest on random data but degraded severely for sorted or reverse-sorted data due to poor pivot selection.  
- Merge Sort used more memory due to temporary arrays for merging.
