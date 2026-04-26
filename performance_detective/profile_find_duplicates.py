"""
Profile the find_duplicates function to identify bottlenecks.
"""

import cProfile
import pstats
from io import StringIO
from src.data_processor import find_duplicates

# Create test dataset (medium size for reasonable profiling time)
test_data = list(range(1000)) + list(range(1000))  # 2000 items, each duplicated

print("Profiling find_duplicates with 2000 items (1000 duplicates)...\n")

# Run profiler
profiler = cProfile.Profile()
profiler.enable()
result = find_duplicates(test_data)
profiler.disable()

# Print detailed statistics
stats = pstats.Stats(profiler)
stats.strip_dirs()
stats.sort_stats('cumulative')
print("\n=== Top functions by cumulative time ===")
stats.print_stats(10)

stats.sort_stats('tottime')
print("\n=== Top functions by total time (self) ===")
stats.print_stats(10)

print(f"\nResult: Found {len(result)} duplicates")
