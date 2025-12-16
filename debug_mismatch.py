#!/usr/bin/env python3
"""Debug the mismatch case"""

from edc import encode_checksum
from collections import defaultdict
import bisect

bits = "11110000111100001111000011110000"
n = len(bits)

# Calculate deltas
deltas = []
for i in range(n):
    bit_pos = i % 16
    bit_value = 2 ** (15 - bit_pos)
    deltas.append(bit_value if bits[i] == '0' else -bit_value)

print("Deltas:")
for i in range(0, n, 16):
    print(f"  Word {i//16}: {deltas[i:i+16]}")

# Find all valid triples by brute force
print("\nBrute force results:")
original_checksum = encode_checksum(bits)
print(f"Original checksum: {original_checksum}")

found_triples = []
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            bits_list = list(bits)
            bits_list[i] = '0' if bits_list[i] == '1' else '1'
            bits_list[j] = '0' if bits_list[j] == '1' else '1'
            bits_list[k] = '0' if bits_list[k] == '1' else '1'
            modified_bits = ''.join(bits_list)
            
            if encode_checksum(modified_bits) == original_checksum:
                total_delta = deltas[i] + deltas[j] + deltas[k]
                found_triples.append((i, j, k, total_delta))
                print(f"  ({i:2d}, {j:2d}, {k:2d}): delta_sum = {total_delta:6d}")

print(f"\nTotal found by brute force: {len(found_triples)}")

# Now run optimized algorithm
delta_dict = defaultdict(list)
for i in range(n):
    delta_dict[deltas[i]].append(i)

print("\nOptimized algorithm:")
count = 0
found_opt = []
for i in range(n):
    for j in range(i + 1, n):
        sum_ij = deltas[i] + deltas[j]
        
        required_delta_0 = -sum_ij
        required_delta_wrap = (2**16 - 1) - sum_ij
        
        if required_delta_0 == required_delta_wrap:
            print(f"  SAME required_delta for i={i}, j={j}: {required_delta_0}")
            if required_delta_0 in delta_dict:
                k_list = delta_dict[required_delta_0]
                idx = bisect.bisect_right(k_list, j)
                count += len(k_list) - idx
                for k_idx in range(idx, len(k_list)):
                    found_opt.append((i, j, k_list[k_idx]))
        else:
            if required_delta_0 in delta_dict:
                k_list = delta_dict[required_delta_0]
                idx = bisect.bisect_right(k_list, j)
                count += len(k_list) - idx
                for k_idx in range(idx, len(k_list)):
                    found_opt.append((i, j, k_list[k_idx]))
            
            if required_delta_wrap in delta_dict:
                k_list = delta_dict[required_delta_wrap]
                idx = bisect.bisect_right(k_list, j)
                count += len(k_list) - idx
                for k_idx in range(idx, len(k_list)):
                    found_opt.append((i, j, k_list[k_idx]))

print(f"Total found by optimized: {count}")
print(f"Optimized triples: {sorted(found_opt)}")
print(f"Brute force triples: {sorted([(i,j,k) for i,j,k,_ in found_triples])}")

# Find missing
brute_set = set((i,j,k) for i,j,k,_ in found_triples)
opt_set = set(found_opt)
missing = brute_set - opt_set
print(f"\nMissing triples: {missing}")

for i, j, k in missing:
    total = deltas[i] + deltas[j] + deltas[k]
    print(f"  ({i}, {j}, {k}): delta[{i}]={deltas[i]}, delta[{j}]={deltas[j]}, delta[{k}]={deltas[k]}, sum={total}")
