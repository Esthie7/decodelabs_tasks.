"""
DecodeLabs Cyber Security Project 2
Basic Encryption and Decryption using the Caesar Cipher

Console version.
"""


def shift_character(character: str, shift: int) -> str:
    """
    Shift one alphabetic character.

    Uppercase and lowercase letters keep their original case.
    Spaces, numbers, and punctuation remain unchanged.
    """
    if "A" <= character <= "Z":
        base = ord("A")
        return chr((ord(character) - base + shift) % 26 + base)

    if "a" <= character <= "z":
        base = ord("a")
        return chr((ord(character) - base + shift) % 26 + base)

    return character


def encrypt_text(plaintext: str, key: int) -> str:
    """Encrypt plaintext using the Caesar cipher."""
    return "".join(
        shift_character(character, key)
        for character in plaintext
    )


def decrypt_text(ciphertext: str, key: int) -> str:
    """Decrypt ciphertext using the same Caesar key."""
    return "".join(
        shift_character(character, -key)
        for character in ciphertext
    )


def read_shift_key() -> int:
    """Ask the user for a valid shift key between 1 and 25."""
    while True:
        value = input("Enter the shift key (1-25): ").strip()

        try:
            key = int(value)
        except ValueError:
            print("Error: the shift key must be an integer.\n")
            continue

        if 1 <= key <= 25:
            return key

        print("Error: the shift key must be between 1 and 25.\n")


def main() -> None:
    """Run the complete encryption and decryption cycle."""
    print("=" * 60)
    print("BASIC ENCRYPTION AND DECRYPTION")
    print("Caesar Cipher - DecodeLabs Cyber Security Project 2")
    print("=" * 60)

    plaintext = input("\nEnter the text to encrypt: ")
    key = read_shift_key()

    ciphertext = encrypt_text(plaintext, key)
    decrypted_text = decrypt_text(ciphertext, key)

    print("\n" + "-" * 60)
    print("RESULTS")
    print("-" * 60)
    print(f"Original text  : {plaintext}")
    print(f"Shift key      : {key}")
    print(f"Encrypted text : {ciphertext}")
    print(f"Decrypted text : {decrypted_text}")

    if decrypted_text == plaintext:
        print("\nValidation: SUCCESS")
        print("The decrypted text matches the original text.")
    else:
        print("\nValidation: FAILED")
        print("The decrypted text does not match the original text.")

    print("=" * 60)


if __name__ == "__main__":
    main()
