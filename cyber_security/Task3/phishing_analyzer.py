"""
DecodeLabs Cyber Security Project 3
Phishing Awareness Analysis

This program performs static text analysis only.
It never opens links, executes attachments, or connects to the Internet.
"""

import re
import sys
from pathlib import Path
from urllib.parse import urlparse


SUSPICIOUS_KEYWORDS = {
    "urgent": 2,
    "immediately": 2,
    "action required": 2,
    "final warning": 3,
    "account suspended": 3,
    "account locked": 3,
    "verify your account": 3,
    "confirm your identity": 3,
    "password": 2,
    "mfa code": 3,
    "security code": 2,
    "payment failed": 3,
    "wire transfer": 3,
    "strictly confidential": 2,
    "do not contact anyone": 3,
    "do not tell anyone": 3,
    "within 24 hours": 2,
    "click here": 2,
    "scan the qr code": 3,
}

URL_SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
}

DANGEROUS_EXTENSIONS = {
    ".exe",
    ".bat",
    ".cmd",
    ".scr",
    ".js",
    ".vbs",
    ".ps1",
    ".html",
    ".htm",
    ".zip",
    ".rar",
    ".iso",
}

TRUSTED_BRANDS = {
    "microsoft": "microsoft.com",
    "google": "google.com",
    "paypal": "paypal.com",
    "amazon": "amazon.com",
}


def extract_urls(text: str) -> list[str]:
    """Extract HTTP and HTTPS URLs without opening them."""
    return re.findall(r"https?://[^\s<>\"]+", text, flags=re.IGNORECASE)


def extract_email_addresses(text: str) -> list[str]:
    """Extract email addresses from a text."""
    pattern = r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"
    return re.findall(pattern, text)


def extract_attachments(text: str) -> list[str]:
    """Extract filenames that use potentially risky extensions."""
    extensions = "|".join(ext.lstrip(".") for ext in DANGEROUS_EXTENSIONS)
    pattern = rf"\b[\w\- ]+\.(?:{extensions})\b"
    return re.findall(pattern, text, flags=re.IGNORECASE)


def get_from_line(text: str) -> str:
    """Return the value of the From header."""
    match = re.search(r"^From:\s*(.+)$", text, flags=re.IGNORECASE | re.MULTILINE)
    return match.group(1).strip() if match else ""


def analyze_sender(text: str) -> tuple[int, list[str]]:
    """Check the sender identity and the sender domain."""
    score = 0
    findings: list[str] = []

    from_line = get_from_line(text)
    addresses = extract_email_addresses(from_line)

    if not addresses:
        return 1, ["No valid sender address was found in the From header."]

    sender_address = addresses[0].lower()
    sender_domain = sender_address.split("@")[-1]
    display_identity = from_line.lower()

    for brand, official_domain in TRUSTED_BRANDS.items():
        if brand in display_identity:
            matches_official_domain = (
                sender_domain == official_domain
                or sender_domain.endswith("." + official_domain)
            )
            if not matches_official_domain:
                score += 4
                findings.append(
                    f"Sender-domain mismatch: the message claims to represent "
                    f"{brand.title()}, but the sender domain is {sender_domain}."
                )

    if sender_domain.startswith("xn--") or ".xn--" in sender_domain:
        score += 4
        findings.append("The sender domain uses Punycode and may be deceptive.")

    if sender_domain.count("-") >= 2:
        score += 1
        findings.append("The sender domain contains several hyphens.")

    return score, findings


def analyze_url(url: str) -> tuple[int, list[str]]:
    """Analyze a URL without visiting it."""
    score = 0
    findings: list[str] = []

    try:
        clean_url = url.rstrip(".,);]")
        parsed = urlparse(clean_url)
        domain = (parsed.hostname or "").lower()

        if not domain:
            return 4, ["The URL has no valid domain."]

        if domain in URL_SHORTENERS:
            score += 3
            findings.append(f"URL shortener detected: {domain}.")

        if domain.count(".") >= 3:
            score += 2
            findings.append(f"Many nested subdomains detected: {domain}.")

        trust_words = {"login", "secure", "verify", "account", "support", "update"}
        detected_words = sorted(word for word in trust_words if word in domain)
        if detected_words:
            score += 2
            findings.append(
                "The domain uses trust-related words: "
                + ", ".join(detected_words)
                + "."
            )

        if domain.startswith("xn--") or ".xn--" in domain:
            score += 4
            findings.append("The URL uses Punycode and may be a homograph attack.")

        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", domain):
            score += 4
            findings.append("The URL uses a raw IP address.")

        if "@" in clean_url:
            score += 3
            findings.append("The URL contains the @ character.")

        if parsed.scheme.lower() != "https":
            score += 1
            findings.append("The URL does not use HTTPS.")

        labels = domain.split(".")
        if len(labels) >= 3:
            brand_names = set(TRUSTED_BRANDS.keys())
            deceptive_brand_names = set(labels[:-2]) & brand_names
            if deceptive_brand_names:
                score += 4
                findings.append(
                    "A trusted brand name appears only in a subdomain, "
                    "not in the root domain."
                )

    except ValueError:
        score += 4
        findings.append("The URL could not be parsed safely.")

    return score, findings


def classify(score: int) -> tuple[str, str]:
    """Convert the risk score into a final classification and action."""
    if score <= 2:
        return (
            "SAFE",
            "Close the triage after normal verification.",
        )

    if score <= 7:
        return (
            "SUSPICIOUS",
            "Do not click. Warn the user and verify through an official channel.",
        )

    return (
        "MALICIOUS",
        "Do not interact. Block the message and escalate the incident.",
    )


def analyze_message(text: str) -> dict:
    """Analyze the complete content of an email or message."""
    score = 0
    findings: list[str] = []
    lower_text = text.lower()

    sender_score, sender_findings = analyze_sender(text)
    score += sender_score
    findings.extend(sender_findings)

    for keyword, points in SUSPICIOUS_KEYWORDS.items():
        if keyword in lower_text:
            score += points
            findings.append(f"Suspicious expression detected: '{keyword}'.")

    urls = extract_urls(text)
    for url in urls:
        url_score, url_findings = analyze_url(url)
        score += url_score
        findings.extend(f"URL {url}: {item}" for item in url_findings)

    attachments = extract_attachments(text)
    for attachment in attachments:
        extension = Path(attachment).suffix.lower()
        if extension in DANGEROUS_EXTENSIONS:
            score += 4
            findings.append(
                f"Potentially dangerous attachment detected: {attachment}."
            )

    authority_terms = ("ceo", "chief executive", "director", "it security")
    if any(term in lower_text for term in authority_terms):
        score += 1
        findings.append("The message uses authority as a psychological trigger.")

    isolation_terms = (
        "do not contact anyone",
        "do not reply",
        "keep this secret",
        "do not tell anyone",
    )
    if any(term in lower_text for term in isolation_terms):
        score += 3
        findings.append(
            "The message discourages independent verification."
        )

    sensitive_requests = (
        "send your password",
        "share your password",
        "send your mfa code",
        "share your mfa code",
        "credit card number",
    )
    if any(term in lower_text for term in sensitive_requests):
        score += 5
        findings.append("The message directly requests sensitive information.")

    classification, action = classify(score)

    return {
        "score": score,
        "classification": classification,
        "action": action,
        "urls": urls,
        "attachments": attachments,
        "findings": findings,
    }


def display_result(file_name: str, result: dict) -> None:
    """Display the analysis result."""
    print("\n" + "=" * 72)
    print(f"FILE: {file_name}")
    print(f"RISK SCORE: {result['score']}")
    print(f"CLASSIFICATION: {result['classification']}")
    print(f"RECOMMENDED ACTION: {result['action']}")
    print("\nRED FLAGS:")

    if result["findings"]:
        for number, finding in enumerate(result["findings"], start=1):
            print(f"{number}. {finding}")
    else:
        print("No important red flag was detected.")

    print("=" * 72)


def choose_file_with_dialog() -> Path | None:
    """
    Open a graphical file-selection window.
    This is useful when the project is run from VS Code.
    """
    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()

        selected_file = filedialog.askopenfilename(
            title="Select an email sample to analyze",
            initialdir=str(Path(__file__).resolve().parent / "samples"),
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )

        root.destroy()
        return Path(selected_file) if selected_file else None

    except Exception:
        return None


def main() -> None:
    """Run the analyzer."""
    print("PHISHING AWARENESS ANALYSIS TOOL")
    print("The program does not open URLs or execute attachments.")

    if len(sys.argv) > 1:
        selected_path = Path(" ".join(sys.argv[1:]).strip('"'))
    else:
        selected_path = choose_file_with_dialog()

        if selected_path is None:
            manual_path = input(
                "\nEnter the path of the text file to analyze: "
            ).strip().strip('"')
            selected_path = Path(manual_path)

    if not selected_path.exists() or not selected_path.is_file():
        print("Error: the selected file does not exist.")
        return

    try:
        message = selected_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("Error: the file must be saved in UTF-8 format.")
        return
    except OSError as error:
        print(f"Error while reading the file: {error}")
        return

    result = analyze_message(message)
    display_result(selected_path.name, result)


if __name__ == "__main__":
    main()
