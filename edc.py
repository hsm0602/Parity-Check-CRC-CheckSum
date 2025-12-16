from typing import (
    List,
    Tuple,
)


def encode_1dpc(bits: str,
                dataword_size: int = 4,
                ) -> List[str]:
    """
        1차원 패리티 검사 코드의 코드워드 생성하는 함수

        Args:
            bits: 비트열
            dataword_size: 데이터워드 크기

        Returns:
            codewords: 1차원 패리티 검사 코드의 코드워드 리스트
    """
    codewords = []

    # TODO: 여기를 구현
    # ================================
    for i in range(0, len(bits), dataword_size):
        dataword = bits[i:i+dataword_size]
        # Pad with zeros if needed
        if len(dataword) < dataword_size:
            dataword = dataword + '0' * (dataword_size - len(dataword))
        
        # Calculate parity bit (even parity)
        parity = str(dataword.count('1') % 2)
        codeword = dataword + parity
        codewords.append(codeword)
    # ================================

    return codewords


def verify_1dpc(codewords: List[str]) -> List[bool]:
    """
        1차원 패리티 검사 코드의 코드워드를 검사하는 함수

        Args:
            codewords: 1차원 패리티 검사 코드의 코드워드 리스트

        Returns:
            verifications: 1차원 패리티 검사 코드의 코드워드 검사 결과 리스트
    """
    verifications = []

    # TODO: 여기를 구현
    # ================================
    for codeword in codewords:
        # Count the number of 1s in the codeword
        # Verification passes if count is even (even parity check)
        verifications.append(codeword.count('1') % 2 == 0)
    # ================================

    return verifications


def encode_2dpc(bits: str,
                dataword_size: int = 4,
                ) -> List[str]:
    """
        2차원 패리티 검사 코드의 코드워드 생성하는 함수

        Args:
            bits: 비트열
            dataword_size: 데이터워드 크기

        Returns:
            codewords: 2차원 패리티 검사 코드의 코드워드 리스트
    """
    codewords = []

    # TODO: 여기를 구현
    # ================================
    # First, encode using 1D parity check to get row parities
    for i in range(0, len(bits), dataword_size):
        dataword = bits[i:i+dataword_size]
        # Pad with zeros if needed
        if len(dataword) < dataword_size:
            dataword = dataword + '0' * (dataword_size - len(dataword))
        
        # Calculate row parity bit (even parity)
        parity = str(dataword.count('1') % 2)
        codeword = dataword + parity
        codewords.append(codeword)
    
    # Now add column parity codeword
    if len(codewords) > 0:
        col_parity_word = ''
        codeword_len = len(codewords[0])
        for col in range(codeword_len):
            col_bits = ''.join(codewords[row][col] for row in range(len(codewords)))
            col_parity_word += str(col_bits.count('1') % 2)
        codewords.append(col_parity_word)
    # ================================

    return codewords


def verify_2dpc(codewords: List[str]) -> Tuple[List[bool], List[bool]]:
    """
        2차원 패리티 검사 코드의 코드워드를 검사하는 함수

        Args:
            codewords: 2차원 패리티 검사 코드의 코드워드 리스트

        Returns:
            verifications_row: 행 단위 2차원 패리티 검사 코드의 코드워드 검사 결과 리스트
            verifications_col: 열 단위 2차원 패리티 검사 코드의 코드워드 검사 결과 리스트
    """
    verifications_row = []
    verifications_col = []

    # TODO: 여기를 구현
    # ================================
    # Verify row parities (each codeword should have even number of 1s)
    for codeword in codewords:
        verifications_row.append(codeword.count('1') % 2 == 0)
    
    # Verify column parities
    if len(codewords) > 0:
        codeword_len = len(codewords[0])
        for col in range(codeword_len):
            col_bits = ''.join(codewords[row][col] for row in range(len(codewords)))
            verifications_col.append(col_bits.count('1') % 2 == 0)
    # ================================

    return verifications_row, verifications_col


def encode_crc3(bits: str) -> List[str]:
    """
        CRC-3 코드의 코드워드 생성하는 함수

        Args:
            bits: 비트열

        Returns:
            codewords: CRC-3 코드의 코드워드 리스트
    """
    codewords = []

    # TODO: 여기를 구현
    # ================================
    generator = '1011'  # CRC-3 generator
    k = 4  # dataword size
    r = len(generator) - 1  # remainder size (3 bits)
    
    for i in range(0, len(bits), k):
        dataword = bits[i:i+k]
        # Pad with zeros if needed
        if len(dataword) < k:
            dataword = dataword + '0' * (k - len(dataword))
        
        # Append r zeros to dataword for division
        dividend = dataword + '0' * r
        dividend_list = list(dividend)
        
        # Perform polynomial division (XOR)
        for j in range(len(dataword)):
            if dividend_list[j] == '1':
                for l in range(len(generator)):
                    dividend_list[j + l] = str(int(dividend_list[j + l]) ^ int(generator[l]))
        
        # The remainder is the last r bits
        remainder = ''.join(dividend_list[-r:])
        codeword = dataword + remainder
        codewords.append(codeword)
    # ================================

    return codewords


def verify_crc3(codewords: List[str]) -> List[bool]:
    """
        CRC-3 코드의 코드워드 검사하는 함수

        Args:
            codewords: CRC-3 코드의 코드워드 리스트

        Returns:
            verifications: CRC-3 코드의 코드워드 검사 결과 리스트
    """
    verifications = []

    # TODO: 여기를 구현
    # ================================
    generator = '1011'  # CRC-3 generator
    
    for codeword in codewords:
        # Perform polynomial division on the entire codeword
        dividend_list = list(codeword)
        
        # Perform polynomial division (XOR)
        for j in range(len(codeword) - len(generator) + 1):
            if dividend_list[j] == '1':
                for l in range(len(generator)):
                    dividend_list[j + l] = str(int(dividend_list[j + l]) ^ int(generator[l]))
        
        # Check if remainder is all zeros
        remainder = ''.join(dividend_list[-(len(generator) - 1):])
        verifications.append(remainder == '0' * (len(generator) - 1))
    # ================================

    return verifications


def encode_crc8(bits: str) -> List[str]:
    """
        CRC-8 코드의 코드워드 생성하는 함수

        Args:
            bits: 비트열

        Returns:
            codewords: CRC-8 코드의 코드워드 리스트
    """
    codewords = []

    # TODO: 여기를 구현
    # ================================
    generator = '100000111'  # CRC-8 generator
    k = 16  # dataword size
    r = len(generator) - 1  # remainder size (8 bits)
    
    for i in range(0, len(bits), k):
        dataword = bits[i:i+k]
        # Pad with zeros if needed
        if len(dataword) < k:
            dataword = dataword + '0' * (k - len(dataword))
        
        # Append r zeros to dataword for division
        dividend = dataword + '0' * r
        dividend_list = list(dividend)
        
        # Perform polynomial division (XOR)
        for j in range(len(dataword)):
            if dividend_list[j] == '1':
                for l in range(len(generator)):
                    dividend_list[j + l] = str(int(dividend_list[j + l]) ^ int(generator[l]))
        
        # The remainder is the last r bits
        remainder = ''.join(dividend_list[-r:])
        codeword = dataword + remainder
        codewords.append(codeword)
    # ================================

    return codewords


def verify_crc8(codewords: List[str]) -> List[bool]:
    """
        CRC-8 코드의 코드워드 검사하는 함수

        Args:
            codewords: CRC-8 코드의 코드워드 리스트

        Returns:
            verifications: CRC-8 코드의 코드워드 검사 결과 리스트
    """
    verifications = []

    # TODO: 여기를 구현
    # ================================
    generator = '100000111'  # CRC-8 generator
    
    for codeword in codewords:
        # Perform polynomial division on the entire codeword
        dividend_list = list(codeword)
        
        # Perform polynomial division (XOR)
        for j in range(len(codeword) - len(generator) + 1):
            if dividend_list[j] == '1':
                for l in range(len(generator)):
                    dividend_list[j + l] = str(int(dividend_list[j + l]) ^ int(generator[l]))
        
        # Check if remainder is all zeros
        remainder = ''.join(dividend_list[-(len(generator) - 1):])
        verifications.append(remainder == '0' * (len(generator) - 1))
    # ================================

    return verifications


def encode_checksum(bits: str) -> int:
    """
        16-bit checksum을 계산하는 함수

        Args:
            bits: 비트열

        Returns:
            checksum: 검사합
    """
    checksum = 0

    # TODO: 여기를 구현
    # ================================
    word_size = 16
    total = 0
    
    # Split bits into 16-bit words and sum them
    for i in range(0, len(bits), word_size):
        word = bits[i:i+word_size]
        # Pad with zeros if needed
        if len(word) < word_size:
            word = word + '0' * (word_size - len(word))
        
        # Convert to integer and add
        word_value = int(word, 2)
        total += word_value
        
        # Handle overflow (one's complement addition)
        if total > 0xFFFF:
            total = (total & 0xFFFF) + (total >> 16)
    
    # Take one's complement (invert all bits)
    checksum = total ^ 0xFFFF
    # ================================

    return checksum


def verify_checksum(bits: str, checksum: int) -> bool:
    """
        16-bit checksum을 검사하는 함수

        Args:
            bits: 비트열
            checksum: 검사합

        Returns:
            verification: 검사합 검사 결과
    """
    verification = None

    # TODO: 여기를 구현
    # ================================
    # Compute the checksum and compare with the given checksum
    computed_checksum = encode_checksum(bits)
    verification = (computed_checksum == checksum)
    # ================================

    return verification


def num_triples_same_checksum(bits: str) -> int:
    """
        주어진 비트열에 대해, 해밍 거리가 3이고 16-bit checksum이 동일한 모든 비트열의 경우의 수를 구하는 함수

        Args:
            bits: 비트열

        Returns:
            count: 경우의 수
    """
    count = 0

    # TODO: 여기를 구현
    # ================================
    import bisect
    from collections import defaultdict
    
    n = len(bits)
    
    # Calculate delta for each bit position
    deltas = []
    for i in range(n):
        bit_pos = i % 16
        bit_value = 2 ** (15 - bit_pos)
        deltas.append(bit_value if bits[i] == '0' else -bit_value)
    
    # Build dictionary: delta_value -> sorted list of indices
    delta_dict = defaultdict(list)
    for i in range(n):
        delta_dict[deltas[i]].append(i)
    
    # For each pair (i, j), find k such that sum doesn't change checksum
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            sum_ij = deltas[i] + deltas[j]
            
            # Calculate all three required deltas
            req_0 = -sum_ij
            req_pos = (2**16 - 1) - sum_ij
            req_neg = -(2**16 - 1) - sum_ij
            
            # Check which are unique to avoid double counting
            unique_reqs = []
            if req_0 == req_pos == req_neg:
                unique_reqs = [req_0]
            elif req_0 == req_pos:
                unique_reqs = [req_0, req_neg]
            elif req_0 == req_neg:
                unique_reqs = [req_0, req_pos]
            elif req_pos == req_neg:
                unique_reqs = [req_0, req_pos]
            else:
                unique_reqs = [req_0, req_pos, req_neg]
            
            # Count k values for each unique required delta
            for req in unique_reqs:
                if req in delta_dict:
                    k_list = delta_dict[req]
                    idx = bisect.bisect_right(k_list, j)
                    count += len(k_list) - idx
    # ================================
    # ================================

    return count
