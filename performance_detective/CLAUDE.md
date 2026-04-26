# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Performance Detective is an educational project containing **intentionally inefficient** Python functions designed to demonstrate common performance bottlenecks. The goal is to identify, analyze, and optimize these issues using profiling and benchmarking tools.

**IMPORTANT**: The inefficiencies in `src/data_processor.py` are deliberate and documented. Each function includes comments explaining the performance issues (O(n²) algorithms, inefficient data structures, unnecessary repeated computations). This is a learning exercise about performance optimization.

## Commands

### Setup
```bash
pip install -r requirements.txt
```

### Testing
```bash
# Run all tests with benchmarks
pytest src/test_performance.py

# Run specific benchmark test
pytest src/test_performance.py::test_find_duplicates_large -v

# Run correctness tests only (no benchmarks)
pytest src/test_performance.py::TestCorrectness -v

# Run with detailed benchmark output
pytest src/test_performance.py --benchmark-verbose
```

### Data Generation
```bash
# Generate sample CSV data
python data/generate_sample_data.py
```

## Architecture

### Core Module: `src/data_processor.py`
Contains four intentionally inefficient functions demonstrating different performance anti-patterns:

- **`find_duplicates(items)`**: O(n²) nested loop implementation with inefficient list lookup
- **`calculate_statistics(data)`**: Multiple passes through data, O(n²) mode calculation using `.count()` in loop
- **`filter_and_transform(data, threshold)`**: String concatenation in loop creating new string objects repeatedly
- **`process_large_dataset(data, operations)`**: Combines all above inefficiencies for comprehensive benchmarking

### Test Suite: `src/test_performance.py`
Uses `pytest-benchmark` to measure performance across three dataset sizes:
- Small: 100 items
- Medium: 1,000 items  
- Large: 10,000 items

Fixtures provide consistent test data with duplicates. Separate `TestCorrectness` class validates algorithmic correctness independent of performance.

### Expected Workflow
1. Run benchmarks to establish baseline performance
2. Profile functions to identify bottlenecks
3. Optimize implementations (e.g., use sets for O(1) lookup, Counter for frequency counting, join() for string building)
4. Re-run benchmarks to measure improvements
5. Verify correctness tests still pass

## Dependencies

- **pytest + pytest-benchmark**: Testing and performance measurement
- **memory-profiler**: Memory usage analysis
- **pandas**: Data manipulation (for CSV handling)
- **matplotlib**: Visualization of benchmark results
