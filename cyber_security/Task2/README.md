# Basic Encryption and Decryption

## DecodeLabs Cyber Security — Project 2

This project implements a simple Caesar cipher in Python.

It runs in the console and allows the user to:

- enter plaintext;
- choose a shift key between 1 and 25;
- encrypt the plaintext;
- decrypt the ciphertext;
- display the original, encrypted, and decrypted text;
- verify that decryption restores the original message;
- preserve uppercase letters, lowercase letters, spaces, numbers, and punctuation.

## Project Files

```text
Cyber_Security_Project_2_Console/
├── caesar_cipher.py
├── README.md
└── algorithm_explanation.md
```

## Requirements

- Python 3.10 or newer
- Visual Studio Code
- No external package is required

## How to Run in VS Code

1. Open the project folder in Visual Studio Code.
2. Open `caesar_cipher.py`.
3. Click **Run Python File** in the upper-right corner.
4. Enter the text in the VS Code terminal.
5. Enter a shift key between 1 and 25.
6. Read the original, encrypted, and decrypted output.

## Example

```text
Enter the text to encrypt: HELLO WORLD
Enter the shift key (1-25): 3
```

Output:

```text
Original text  : HELLO WORLD
Shift key      : 3
Encrypted text : KHOOR ZRUOG
Decrypted text : HELLO WORLD

Validation: SUCCESS
The decrypted text matches the original text.
```

## Caesar Cipher Formulas

Encryption:

```text
E(x) = (x + key) mod 26
```

Decryption:

```text
D(x) = (x - key) mod 26
```

## Features

- validates the shift key;
- handles alphabet wrap-around;
- preserves uppercase and lowercase letters;
- preserves spaces, numbers, and punctuation;
- automatically checks the decrypted output.

## Security Limitation

The Caesar cipher is intended for learning only.

It is not secure for protecting real confidential information because:

- it has only 25 useful keys;
- every key can be tested quickly;
- letter-frequency patterns remain visible;
- the same plaintext letter always produces the same ciphertext letter.
