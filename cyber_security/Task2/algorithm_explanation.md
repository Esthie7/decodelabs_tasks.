# Caesar Cipher Algorithm Explanation

## 1. Objective

The Caesar cipher replaces each letter with another letter located a fixed number of positions later in the alphabet.

The fixed number is called the **shift key**.

Example with key `3`:

```text
A -> D
B -> E
C -> F
...
X -> A
Y -> B
Z -> C
```

## 2. IPO Model

The program follows the Input–Process–Output model.

### Input

The user provides:

- plaintext;
- a shift key between 1 and 25.

### Process

The program:

1. reads each character;
2. checks whether it is uppercase, lowercase, or non-alphabetic;
3. converts a letter to an integer with `ord()`;
4. applies the shift;
5. uses `% 26` to remain inside the alphabet;
6. converts the result back to a character with `chr()`;
7. reverses the shift during decryption.

### Output

The program displays:

- original text;
- encrypted text;
- decrypted text;
- validation result.

## 3. Alphabet Positions

The alphabet can be represented with positions from 0 to 25:

```text
A = 0
B = 1
C = 2
...
Z = 25
```

Python uses ASCII/Unicode integer values internally.

Examples:

```python
ord("A")  # 65
ord("Z")  # 90
ord("a")  # 97
ord("z")  # 122
```

The `chr()` function performs the reverse operation:

```python
chr(65)  # "A"
chr(97)  # "a"
```

## 4. Encryption Formula

The encryption formula is:

```text
E(x) = (x + n) mod 26
```

Where:

- `x` is the original character position;
- `n` is the shift key;
- `E(x)` is the encrypted character position.

### Example: Encrypt A with Key 3

```text
A = 0
(0 + 3) mod 26 = 3
3 = D
```

Therefore:

```text
A -> D
```

## 5. Modular Wrap-Around

Modulo 26 allows the result to return to the beginning of the alphabet.

### Example: Encrypt Y with Key 3

```text
Y = 24
24 + 3 = 27
27 mod 26 = 1
1 = B
```

Therefore:

```text
Y -> B
```

## 6. Decryption Formula

The decryption formula is:

```text
D(x) = (x - n) mod 26
```

The same key is used, but the shift is reversed.

### Example: Decrypt D with Key 3

```text
D = 3
(3 - 3) mod 26 = 0
0 = A
```

Therefore:

```text
D -> A
```

## 7. Python Transformation

For an uppercase letter:

```python
base = ord("A")
encrypted_character = chr(
    (ord(character) - base + key) % 26 + base
)
```

For a lowercase letter:

```python
base = ord("a")
encrypted_character = chr(
    (ord(character) - base + key) % 26 + base
)
```

Decryption uses the negative key:

```python
decrypted_character = shift_character(character, -key)
```

## 8. Spaces, Numbers, and Punctuation

Only English alphabetic characters are shifted.

The following characters remain unchanged:

- spaces;
- numbers;
- punctuation marks;
- symbols.

Example:

```text
Plaintext : Meet me at 10:30!
Key       : 3
Ciphertext: Phhw ph dw 10:30!
```

## 9. Pseudocode

```text
START

DISPLAY project title

READ plaintext
READ shift key

FOR each character in plaintext:

    IF character is uppercase:
        shift inside A-Z using modulo 26

    ELSE IF character is lowercase:
        shift inside a-z using modulo 26

    ELSE:
        keep character unchanged

STORE encrypted text

FOR each character in encrypted text:
    apply the opposite shift

STORE decrypted text

DISPLAY:
    original text
    encrypted text
    decrypted text

IF decrypted text equals original text:
    DISPLAY validation success
ELSE:
    DISPLAY validation failed

END
```

## 10. Validation

The main validation condition is:

```text
decrypt(encrypt(plaintext, key), key) == plaintext
```

This proves that the encryption process is reversible when the same key is used.

## 11. Complexity

For a message containing `n` characters:

```text
Time complexity: O(n)
Space complexity: O(n)
```

Each character is processed once during encryption and once during decryption.

## 12. Limitation

The Caesar cipher is not appropriate for modern security.

Its main weaknesses are:

- a very small key space;
- easy brute-force attacks;
- preservation of language-frequency patterns;
- predictable character substitution.

It is useful for understanding basic cryptographic logic, not for protecting sensitive data.
