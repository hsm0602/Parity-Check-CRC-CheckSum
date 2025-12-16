#!/usr/bin/env python3
"""Debug script to understand the checksum collision behavior"""

from edc import encode_checksum

def debug_triples():
    bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')
    original_checksum = encode_checksum(bits)
    n = len(bits)
    
    print(f"Original bits: {bits}")
    print(f"Original checksum: {original_checksum}")
    print(f"Bit length: {n}")
    print()
    
    found = []
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                # Flip bits at positions i, j, k
                bits_list = list(bits)
                bits_list[i] = '0' if bits_list[i] == '1' else '1'
                bits_list[j] = '0' if bits_list[j] == '1' else '1'
                bits_list[k] = '0' if bits_list[k] == '1' else '1'
                modified_bits = ''.join(bits_list)
                
                # Check if checksum is the same
                if encode_checksum(modified_bits) == original_checksum:
                    found.append((i, j, k, modified_bits))
    
    print(f"Found {len(found)} collisions:")
    for i, j, k, mod_bits in found:
        # Calculate deltas
        deltas = []
        for pos in range(n):
            bit_pos = pos % 16
            bit_value = 2 ** (15 - bit_pos)
            if bits[pos] == '0':
                delta = bit_value
            else:
                delta = -bit_value
            deltas.append(delta)
        
        delta_i = deltas[i]
        delta_j = deltas[j]
        delta_k = deltas[k]
        total_delta = delta_i + delta_j + delta_k
        
        print(f"  Positions ({i}, {j}, {k}): delta_sum = {total_delta}")
        print(f"    bit[{i}]={bits[i]}, delta={delta_i}")
        print(f"    bit[{j}]={bits[j]}, delta={delta_j}")
        print(f"    bit[{k}]={bits[k]}, delta={delta_k}")
        print(f"    Modified: {mod_bits}")
        print()

if __name__ == "__main__":
    debug_triples()
