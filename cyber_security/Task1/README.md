# Password Strength Checker

## DecodeLabs Cyber Security — Project 1

This project implements a console-based password strength checker in Python.

The program evaluates a password and classifies it as:

- **WEAK**
- **MEDIUM**
- **STRONG**

It checks:

- password length;
- lowercase letters;
- uppercase letters;
- numbers;
- symbols;
- common-password patterns;
- estimated entropy.

## Project Files

```text
Cyber_Security_Project_1_Console/
├── password_strength_checker.py
├── README.md
└── algorithm_explanation.md
```

## Requirements

- Python 3.10 or newer
- Visual Studio Code
- No external Python package is required

## How to Run in VS Code

1. Open the project folder in Visual Studio Code.
2. Open `password_strength_checker.py`.
3. Click **Run Python File**.
4. Enter a password in the VS Code terminal.
5. The password will not be displayed while typing.
6. Read the strength result and recommendations.

## Classification Policy

### Weak

A password is classified as **WEAK** when:

- it contains fewer than 8 characters;
- it appears in the small common-password list;
- it uses only one or two character categories.

### Medium

A password is classified as **MEDIUM** when:

- it contains at least 8 characters;
- it uses at least three character categories;
- it does not yet meet every strong-password condition.

### Strong

A password is classified as **STRONG** when:

- it contains at least 12 characters;
- it includes lowercase letters;
- it includes uppercase letters;
- it includes numbers;
- it includes symbols;
- it is not in the common-password list.

## Character Categories

The four categories are:

1. lowercase letters;
2. uppercase letters;
3. numbers;
4. symbols.

## Example Results

```text
password
```

Expected result:

```text
WEAK
```

```text
Secure2026
```

Expected result:

```text
MEDIUM
```

```text
Secure@Code2026
```

Expected result:

```text
STRONG
```

## Security Notes

- The program does not print the entered password.
- It does not save the password to a file.
- It does not send the password over a network.
- Python strings cannot be securely overwritten in place, so the project should be treated as an educational checker.
- Estimated entropy is only an approximation. A password can still be predictable even when it contains several character types.

## Project Objective

The project demonstrates:

- string handling;
- conditional logic;
- password-policy validation;
- security awareness;
- basic risk classification.
