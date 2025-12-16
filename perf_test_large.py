#!/usr/bin/env python3
"""Performance test for larger inputs"""

from edc import num_triples_same_checksum
import time

# Test with even larger lengths (approaching 4000 mentioned in README)
test_cases = [
    1000,
    2000,
    3000,
    4000,
]

for length in test_cases:
    # Create a test bit string
    bits = '01' * (length // 2)
    
    print(f"Testing length {length}...")
    start = time.time()
    count = num_triples_same_checksum(bits)
    elapsed = time.time() - start
    
    print(f"  Length {length:4d}: {count:8d} triples found in {elapsed:7.3f}s")
    
    if elapsed > 10:
        print(f"  WARNING: Exceeds 10 second time limit!")
        break
