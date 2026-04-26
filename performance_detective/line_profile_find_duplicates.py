"""
Detailed line-by-line analysis of find_duplicates performance.
"""

import time
from src.data_processor import find_duplicates

# Test with different sizes to show O(n²) complexity
test_sizes = [100, 500, 1000, 2000]

print("=== Performance Analysis: find_duplicates ===\n")
print("Testing how execution time scales with input size:\n")

for size in test_sizes:
    test_data = list(range(size)) + list(range(size))  # Each item duplicated once

    start = time.perf_counter()
    result = find_duplicates(test_data)
    elapsed = time.perf_counter() - start

    # Calculate number of operations for nested loops
    total_items = size * 2
    comparisons = (total_items * (total_items - 1)) // 2  # n*(n-1)/2 comparisons

    print(f"Size: {total_items:5d} items | Time: {elapsed*1000:8.2f}ms | "
          f"Comparisons: {comparisons:,} | Duplicates found: {len(result)}")

print("\n=== Complexity Analysis ===")
print("\nThe function has THREE performance problems:\n")

print("1. **Nested Loop** - O(n²) comparisons:")
print("   for i in range(len(items)):          # Outer: n iterations")
print("       for j in range(i + 1, len(items)):  # Inner: n-1, n-2, ... iterations")
print("   → Total: n*(n-1)/2 comparisons\n")

print("2. **List membership check** - 'items[i] not in duplicates':")
print("   - 'not in' on a list is O(n) (linear search)")
print("   - Called inside nested loop → O(n³) worst case!")
print("   - Gets slower as duplicates list grows\n")

print("3. **Comparison with every pair**:")
print("   - Compares items[0] with items[1], items[2], ..., items[n-1]")
print("   - Then items[1] with items[2], items[3], ..., items[n-1]")
print("   - Even if item already found to be duplicate\n")

print("=== Better Approach ===")
print("Use a set or Counter to track seen items in O(1) time:")
print("- Sets have O(1) lookup instead of O(n)")
print("- Can check for duplicates in single pass → O(n)")
print("- Would reduce 1000x slowdown to linear scaling")
