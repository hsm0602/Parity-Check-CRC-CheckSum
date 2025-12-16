#!/usr/bin/env python3
"""Compare optimized vs brute force on various test cases"""

from edc import encode_checksum

def num_triples_bruteforce(bits):
    """Brute force implementation"""
    original_checksum = encode_checksum(bits)
    n = len(bits)
    count = 0
    
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                # Flip bits at positions i, j, k
                bits_list = list(bits)
                bits_list[i] = '0' if bits_list[i] == '1' else '1'
                bits_list[j] = '0' if bits_list[j] == '1' else '1'
                bits_list[k] = '0' if bits_list[k] == '1' else '1'
                modified_bits = ''.join(bits_list)
                
                if encode_checksum(modified_bits) == original_checksum:
                    count += 1
    return count

def num_triples_optimized(bits):
    """Optimized implementation from edc.py"""
    import bisect
    from collections import defaultdict
    
    n = len(bits)
    
    deltas = []
    for i in range(n):
        bit_pos = i % 16
        bit_value = 2 ** (15 - bit_pos)
        deltas.append(bit_value if bits[i] == '0' else -bit_value)
    
    delta_dict = defaultdict(list)
    for i in range(n):
        delta_dict[deltas[i]].append(i)
    
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            sum_ij = deltas[i] + deltas[j]
            
            required_delta_0 = -sum_ij
            required_delta_wrap = (2**16 - 1) - sum_ij
            
            if required_delta_0 == required_delta_wrap:
                if required_delta_0 in delta_dict:
                    k_list = delta_dict[required_delta_0]
                    idx = bisect.bisect_right(k_list, j)
                    count += len(k_list) - idx
            else:
                if required_delta_0 in delta_dict:
                    k_list = delta_dict[required_delta_0]
                    idx = bisect.bisect_right(k_list, j)
                    count += len(k_list) - idx
                
                if required_delta_wrap in delta_dict:
                    k_list = delta_dict[required_delta_wrap]
                    idx = bisect.bisect_right(k_list, j)
                    count += len(k_list) - idx
    
    return count

# Test cases
test_cases = [
    "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', ''),
    "0" * 32,
    "1" * 32,
    "01" * 16,
    "0011" * 8,
    "1111 0000 1111 0000 / 1111 0000 1111 0000".replace('/', '').replace(' ', ''),
]

for i, bits in enumerate(test_cases):
    brute = num_triples_bruteforce(bits)
    optim = num_triples_optimized(bits)
    match = "✓" if brute == optim else "✗ MISMATCH"
    print(f"Test {i+1}: brute={brute:4d}, optim={optim:4d} {match}")
    if brute != optim:
        print(f"  Bits: {bits}")
