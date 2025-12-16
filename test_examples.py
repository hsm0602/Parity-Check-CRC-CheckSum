#!/usr/bin/env python3
"""Test script to verify the implementations match the expected outputs from README"""

from edc import *

def test_1dpc():
    print("Testing 1D Parity Check...")
    bits = "0000 0101 1110 1111 1".replace(' ', '')
    codewords = encode_1dpc(bits, dataword_size=4)
    print(f"Encoded: {codewords}")
    expected = ['00000', '01010', '11101', '11110', '10001']
    assert codewords == expected, f"Expected {expected}, got {codewords}"
    
    codewords[2] = '11111'
    verifications = verify_1dpc(codewords)
    print(f"Verification: {verifications}")
    expected_verify = [True, True, False, True, True]
    assert verifications == expected_verify, f"Expected {expected_verify}, got {verifications}"
    print("✓ 1D Parity Check PASSED\n")

def test_2dpc():
    print("Testing 2D Parity Check...")
    bits = "0000 0101 1110 1111 1".replace(' ', '')
    codewords = encode_2dpc(bits, dataword_size=4)
    print(f"Encoded: {codewords}")
    expected = ['00000', '01010', '11101', '11110', '10001', '11000']
    assert codewords == expected, f"Expected {expected}, got {codewords}"
    
    codewords[2] = '11111'
    verifications_row, verifications_col = verify_2dpc(codewords)
    print(f"Row verification: {verifications_row}")
    print(f"Col verification: {verifications_col}")
    expected_row = [True, True, False, True, True, True]
    expected_col = [True, True, True, False, True]
    assert verifications_row == expected_row, f"Expected {expected_row}, got {verifications_row}"
    assert verifications_col == expected_col, f"Expected {expected_col}, got {verifications_col}"
    print("✓ 2D Parity Check PASSED\n")

def test_crc3():
    print("Testing CRC-3...")
    bits = "1001 0001".replace(' ', '')
    codewords = encode_crc3(bits)
    print(f"Encoded: {codewords}")
    expected = ['1001110', '0001011']
    assert codewords == expected, f"Expected {expected}, got {codewords}"
    
    codewords[1] = '1001011'
    verifications = verify_crc3(codewords)
    print(f"Verification: {verifications}")
    expected_verify = [True, False]
    assert verifications == expected_verify, f"Expected {expected_verify}, got {verifications}"
    print("✓ CRC-3 PASSED\n")

def test_crc8():
    print("Testing CRC-8...")
    bits = "0000 0001 1111 0000  1010 0101 0001 0000".replace(' ', '')
    codewords = encode_crc8(bits)
    print(f"Encoded: {codewords}")
    expected = ['000000011111000011001011', '101001010001000000101001']
    assert codewords == expected, f"Expected {expected}, got {codewords}"
    
    codewords[1] = '001001010001000000101001'
    verifications = verify_crc8(codewords)
    print(f"Verification: {verifications}")
    expected_verify = [True, False]
    assert verifications == expected_verify, f"Expected {expected_verify}, got {verifications}"
    print("✓ CRC-8 PASSED\n")

def test_checksum():
    print("Testing Checksum...")
    bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')
    checksum = encode_checksum(bits)
    print(f"Checksum: {checksum}")
    expected_checksum = 65022
    assert checksum == expected_checksum, f"Expected {expected_checksum}, got {checksum}"
    
    result1 = verify_checksum(bits, checksum)
    print(f"Verify with correct checksum: {result1}")
    assert result1 == True
    
    result2 = verify_checksum(bits, checksum - 1)
    print(f"Verify with wrong checksum: {result2}")
    assert result2 == False
    print("✓ Checksum PASSED\n")

def test_triples():
    print("Testing num_triples_same_checksum...")
    bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')
    count = num_triples_same_checksum(bits)
    print(f"Count: {count}")
    expected_count = 5
    assert count == expected_count, f"Expected {expected_count}, got {count}"
    print("✓ Triples counting PASSED\n")

if __name__ == "__main__":
    test_1dpc()
    test_2dpc()
    test_crc3()
    test_crc8()
    test_checksum()
    test_triples()
    print("=" * 50)
    print("ALL TESTS PASSED! ✓")
    print("=" * 50)
