"""
DecodeLabs Cyber Security Project 1
Password Strength Checker

Console version.
"""

import math
import string
from getpass import getpass


COMMON_PASSWORDS = {
    "123456",
    "12345678",
    "password",
    "password123",
    "qwerty",
    "qwerty123",
    "admin",
    "admin123",
    "letmein",
    "welcome",
}


def analyze_password(password: str) -> dict:
    """
    Analyze a password using length and character-variety rules.

    Classification policy:
    - WEAK: fewer than 8 characters, common password, or poor variety
    - MEDIUM: at least 8 characters and at least 3 character categories
    - STRONG: at least 12 characters and all 4 character categories
    """
    has_lowercase = any(character.islower() for character in password)
    has_uppercase = any(character.isupper() for character in password)
    has_digit = any(character.isdigit() for character in password)
    has_symbol = any(
        character in string.punctuation
        for character in password
    )

    category_count = sum(
        (
            has_lowercase,
            has_uppercase,
            has_digit,
            has_symbol,
        )
    )

    is_common = password.lower() in COMMON_PASSWORDS

    if has_lowercase:
        lowercase_pool = 26
    else:
        lowercase_pool = 0

    if has_uppercase:
        uppercase_pool = 26
    else:
        uppercase_pool = 0

    if has_digit:
        digit_pool = 10
    else:
        digit_pool = 0

    if has_symbol:
        symbol_pool = len(string.punctuation)
    else:
        symbol_pool = 0

    character_pool = (
        lowercase_pool
        + uppercase_pool
        + digit_pool
        + symbol_pool
    )

    if password and character_pool > 0:
        estimated_entropy = len(password) * math.log2(character_pool)
    else:
        estimated_entropy = 0.0

    if is_common or len(password) < 8 or category_count <= 2:
        strength = "WEAK"
    elif len(password) >= 12 and category_count == 4:
        strength = "STRONG"
    else:
        strength = "MEDIUM"

    recommendations = []

    if len(password) < 8:
        recommendations.append(
            "Use at least 8 characters."
        )
    elif len(password) < 12:
        recommendations.append(
            "Use at least 12 characters for a stronger password."
        )

    if not has_lowercase:
        recommendations.append(
            "Add at least one lowercase letter."
        )

    if not has_uppercase:
        recommendations.append(
            "Add at least one uppercase letter."
        )

    if not has_digit:
        recommendations.append(
            "Add at least one number."
        )

    if not has_symbol:
        recommendations.append(
            "Add at least one symbol."
        )

    if is_common:
        recommendations.append(
            "Avoid common or leaked-style passwords."
        )

    if not recommendations:
        recommendations.append(
            "The password meets all project policy checks."
        )

    return {
        "length": len(password),
        "has_lowercase": has_lowercase,
        "has_uppercase": has_uppercase,
        "has_digit": has_digit,
        "has_symbol": has_symbol,
        "category_count": category_count,
        "is_common": is_common,
        "estimated_entropy": estimated_entropy,
        "strength": strength,
        "recommendations": recommendations,
    }


def display_result(result: dict) -> None:
    """Display the password analysis without printing the password."""
    print("\n" + "=" * 60)
    print("PASSWORD STRENGTH RESULT")
    print("=" * 60)
    print(f"Length                  : {result['length']}")
    print(f"Contains lowercase      : {result['has_lowercase']}")
    print(f"Contains uppercase      : {result['has_uppercase']}")
    print(f"Contains number         : {result['has_digit']}")
    print(f"Contains symbol         : {result['has_symbol']}")
    print(f"Character categories    : {result['category_count']}/4")
    print(f"Common-password match   : {result['is_common']}")
    print(
        f"Estimated entropy       : "
        f"{result['estimated_entropy']:.2f} bits"
    )
    print(f"\nPASSWORD STRENGTH       : {result['strength']}")

    print("\nRECOMMENDATIONS:")
    for number, recommendation in enumerate(
        result["recommendations"],
        start=1,
    ):
        print(f"{number}. {recommendation}")

    print("=" * 60)


def main() -> None:
    """Run the console password-strength checker."""
    print("=" * 60)
    print("PASSWORD STRENGTH CHECKER")
    print("DecodeLabs Cyber Security Project 1")
    print("=" * 60)

    password = getpass(
        "\nEnter a password to evaluate: "
    )

    result = analyze_password(password)
    display_result(result)

    # Remove the local reference after analysis.
    # Python strings cannot be securely overwritten in place.
    password = None


if __name__ == "__main__":
    main()
