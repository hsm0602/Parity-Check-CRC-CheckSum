#!/usr/bin/env python3
"""Performance test for num_triples_same_checksum"""

from edc import num_triples_same_checksum
import time

# Test with varying lengths
test_cases = [
    32,   # Small
    64,   # Medium
    128,  # Large
    256,  # Very large
    512,  # Huge
]

for length in test_cases:
    # Create a test bit string
    bits = '01' * (length // 2)
    
    start = time.time()
    count = num_triples_same_checksum(bits)
    elapsed = time.time() - start
    
    print(f"Length {length:4d}: {count:6d} triples found in {elapsed:6.3f}s")
