#!/usr/bin/env python3
"""Debug when required_delta_0 == required_delta_wrap"""

# When does -sum_ij == (2**16 - 1) - sum_ij?
# -sum_ij == 65535 - sum_ij
# 0 == 65535
# This is never true!

# So our condition is always false, which means we're always in the else block.

# But the real issue might be that we're miscounting when the SAME k value
# satisfies both conditions for DIFFERENT (i,j) pairs.

# Let's think about the actual problem:
# We want: delta[i] + delta[j] + delta[k] to result in no checksum change
# This happens when the total is 0 or when it wraps around in one's complement

# Let's verify the logic with our example:
bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')

n = len(bits)
deltas = []
for i in range(n):
    bit_pos = i % 16
    bit_value = 2 ** (15 - bit_pos)
    deltas.append(bit_value if bits[i] == '0' else -bit_value)

print("Checking for duplicates between Case 1 and Case 2:")
count_case1 = 0
count_case2 = 0
overlap = 0

from collections import defaultdict
delta_dict = defaultdict(list)
for i in range(n):
    delta_dict[deltas[i]].append(i)

for i in range(n):
    for j in range(i + 1, n):
        sum_ij = deltas[i] + deltas[j]
        
        req_0 = -sum_ij
        req_wrap = (2**16 - 1) - sum_ij
        
        # Check if the same delta value appears in both
        if req_0 == req_wrap:
            print(f"  SAME: sum_ij={sum_ij}, req_0={req_0}, req_wrap={req_wrap}")
        
        # Check for actual k values
        if req_0 in delta_dict:
            for k in delta_dict[req_0]:
                if k > j:
                    count_case1 += 1
        
        if req_wrap in delta_dict:
            for k in delta_dict[req_wrap]:
                if k > j:
                    count_case2 += 1
                    # Check if this k was already counted in case 1
                    if req_0 == req_wrap:
                        overlap += 1

print(f"\nCase 1 count: {count_case1}")
print(f"Case 2 count: {count_case2}")
print(f"Overlap: {overlap}")
print(f"Total (without dedup): {count_case1 + count_case2}")
print(f"Expected: 5")
