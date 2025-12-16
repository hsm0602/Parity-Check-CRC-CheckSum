[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/5NgXSY_w)
# [25Fa] CC / Assignment 3

## 문제

**권고**: AI 사용 금지는 물론 아니지만, 이 과제는 무척이나 쉽기 때문에, AI의 도움 전혀 없이 모두 직접 구현해보길 추천합니다. 너무 쉬워서, AI를 사용하게 되면 직접 코딩하는 부분이 **한 줄도** 없게될 수도 있습니다. 그러면 배워가는게 하나도 없게 됩니다. 언제 또 이런걸 구현해보겠어요.

대표적인 오류검출코드(error detection code)인 1차원 패리티 검사, 2차원 패리티 검사, CRC 검사, 검사합을 각각 구현해보자. `edc.py` 코드를 완성하면 된다.

---

### 1. 패리티 검사

주어진 비트열 `bits`를 `dataword_size`개씩 묶은 데이터워드에 대해, 각각 패리티 비트를 오른쪽 끝에 추가하여 코드워드를 생성하면 된다.
만약 한 데이터워드의 크기가 `dataword_size` 보다 작으면, 오른쪽 끝에 0들을 추가하여 `dataword_size` 만큼 크기를 맞춰야한다.

#### 1.1 1차원 패리티 검사

`edc.py` 내의 함수 `encode_1dpc`, `verify_1dpc`를 각각 구현하라.

##### 입력 예시

```python
bits = "0000 0101 1110 1111 1".replace(' ', '')
codewords = encode_1dpc(bits, dataword_size=4)
print(codewords)

codewords[2] = '11111'
verifications = verify_1dpc(codewords)
print(verifications)
```

##### 출력 예시

```python
['00000', '01010', '11101', '11110', '10001']
[True, True, False, True, True]
```

#### 1.2 2차원 패리티 검사

`edc.py` 내의 함수 `encode_2dpc`, `verify_2dpc`를 각각 구현하라.

##### 입력 예시

```python
bits = "0000 0101 1110 1111 1".replace(' ', '')
codewords = encode_2dpc(bits, dataword_size=4)
print(codewords)

codewords[2] = '11111'
verifications_row, verifications_col = verify_2dpc(codewords)
print(verifications_row)
print(verifications_col)
```

##### 출력 예시

```python
['00000', '01010', '11101', '11110', '10001', '11000']
[True, True, False, True, True, True]
[True, True, True, False, True]
```

---

### 2. CRC 검사

주어진 비트열 `bits`를 $k$개씩 묶은 데이터워드에 대해, 각각 CRC의 나머지 코드를 오른쪽 끝에 추가하여 코드워드를 생성하면 된다.
만약 한 데이터워드의 크기가 $k$보다 작으면, 오른쪽 끝에 0들을 추가하여 $k$만큼 크기를 맞춰야한다.

#### 2.1 CRC-3

생성식은 `1011`을 사용하고, $k = 4$다.

`edc.py` 내의 함수 `encode_crc3`, `verify_crc3`을 각각 구현하라.

##### 입력 예시

```python
bits = "1001 0001".replace(' ', '')
codewords = encode_crc3(bits)
print(codewords)

codewords[1] = '1001011'
verifications = verify_crc3(codewords)
print(verifications)
```

##### 출력 예시

```python
['1001110', '0001011']
[True, False]
```

#### 2.2 CRC-8

생성식은 `100000111`을 사용하고, $k = 16$이다.

`edc.py` 내의 함수 `encode_crc8`, `verify_crc8`을 각각 구현하라.

##### 입력 예시

```python
bits = "0000 0001 1111 0000  1010 0101 0001 0000".replace(' ', '')
codewords = encode_crc8(bits)
print(codewords)

codewords[1] = '001001010001000000101001'
verifications = verify_crc8(codewords)
print(verifications)
```

##### 출력 예시

```python
['000000011111000011001011', '101001010001000000101001']
[True, False]
```

---

### 3. 검사합

주어진 비트열 `bits`를 word 단위(즉, 2 bytes = 16 bits)로 묶은 데이터워드들에 대한 16-bit checksum을 계산하면 된다.
만약 한 데이터워드의 크기가 16보다 작으면, 오른쪽 끝에 0들을 추가하여 16만큼 크기를 맞춰야한다.

#### 3.1 구현

1의 보수 덧셈을 사용해야한다.

`edc.py` 내의 함수 `encode_checksum`, `verify_checksum`을 각각 구현하라.

##### 입력 예시

```python
bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')
checksum = encode_checksum(bits)
print(checksum)
print(verify_checksum(bits, checksum))
print(verify_checksum(bits, checksum - 1))
```

##### 출력 예시

```python
65022
True
False
```

#### 3.2 충돌

주어진 비트열 `bits`와 해밍 거리가 $k$고 checksum이 동일한 모든 비트열의 경우의 수를 구하시오.

단, 이렇게 하면 문제가 너무 어렵다. 사실 불가능에 가깝다. 그러니까 $k = 3$으로 고정하자. 이제 문제가 **엄청나게** 쉬워졌다.

예를 들어, 입력 비트열이 다음과 같다고 하자 (편의상 word (16 bit) 단위로 slash를 넣었고, 4 bit 단위로 띄어쓰기를 넣었다):

```text
0000 0001 0000 0001 / 0000 0001 0000 0000
```

이 비트열의 16-bit checksum은 65022다. 이 비트열과 해밍 거리가 3이면서 같은 checksum을 생성하는 비트열은 총 5개가 있고, 다음과 같다:

```text
0000 0000 1000 0001 / 0000 0001 1000 0000
0000 0001 1000 0001 / 0000 0000 1000 0000
0000 0010 0000 0001 / 0000 0000 0000 0000
0000 0000 0000 0001 / 0000 0010 0000 0000
1000 0001 0000 0000 / 1000 0001 0000 0000
```

이제 왜 checksum이 오류 검출만 얼추 가능하고, 정정은 불가능한지 정확하게 알 수 있을 것이다. **아마 평생 잊지 못하는 사실이 될 것이다**. 비트가 3개나 다른데도 checksum이 같은 경우가 이렇게나 많다.

$k = 3$인 경우에 한정된 함수 `num_triples_same_checksum`를 구현하시오.

**힌트**: 이 문제는 어렵지 않다.

##### 입력 예시

```python
bits = "0000 0001 0000 0001 / 0000 0001 0000 0000".replace('/', '').replace(' ', '')
count = num_triples_same_checksum(bits)
print(count)
```

##### 출력 예시

```python
5
```

---

## 세부 과제

1. [20pt] 코드 제출

    * 기본 점수
    * 단, 뭐라도 commit 할 것

2. [60pt] 함수 구현

    * GitHub Classroom의 자동 채점 점수 기준, 비율로 환산 (총 15개의 테스트 케이스)
    * [4pt] `encode_1dpc` 함수 구현
    * [4pt] `verify_1dpc` 함수 구현
    * [4pt] `encode_2dpc` 함수 구현
    * [4pt] `verify_2dpc` 함수 구현
    * [4pt] `encode_crc3` 함수 구현
    * [4pt] `verify_crc3` 함수 구현
    * [4pt] `encode_crc8` 함수 구현
    * [4pt] `verify_crc8` 함수 구현
    * [4pt] `encode_checksum` 함수 구현
    * [4pt] `verify_checksum` 함수 구현
    * [20pt] `num_triples_same_checksum` 함수 구현


3. [20pt] LaTeX 형식으로 보고서 작성

    * LaTeX 형식의 보고서는 e-Campus의 강의자료실 매뉴얼 참고
    * 전체적인 내용을 종합하여 채점
    * 보고서도 가능한 생성형 AI의 도움을 받지 말것 (간략하게만 작성)
    * 각 함수를 구현하기 위한 방법에 대해 기술
    * **1페이지 제한** (초과시 감점), PDF 파일만 e-Campus에 제출

## 세부 사항

* `bits`는 항상 `0`과 `1`로만 이뤄진 str이고, 최대 길이는 4000이다.
* `dataword_size`는 4 이상, 32 이하다.
* `num_triples_same_checksum`의 입력으로는 항상 길이가 16의 배수인 `bits`만 들어온다고 가정한다.
* 그 외 디테일은 코드 분석을 통해 알아낼 것.

## 채점 환경

* 채점 컨테이너: `ubuntu:latest`
* 사용 가능 Python 라이브러리: 없음

## 제한

* 시간 제한: 10초
