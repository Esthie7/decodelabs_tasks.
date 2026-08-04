# Cyber Security Project 3
## Phishing Triage Decision Tree

**Purpose:** This decision tree helps a non-expert user decide whether an incoming email or message is Safe, Suspicious, or Malicious.

---

# 1. Main Decision Tree

```text
START
  |
  v
An email, SMS, QR code, call, or message is received
  |
  v
Was the message expected?
  |
  +--------------------------+
  |                          |
 YES                        NO
  |                          |
  v                          v
Check sender identity      Treat the message as suspicious
and domain                  until verified
  |                          |
  +-------------+------------+
                |
                v
Does the real sender address match the claimed person or organization?
  |
  +--------------------------+
  |                          |
 YES                        NO
  |                          |
  v                          v
Check links and            MALICIOUS INDICATOR
attachments                Do not interact
  |                          |
  |                          v
  |                    Block and Escalate
  |
  v
Does the message contain any of the following?
- urgent deadline
- threat or fear
- authority pressure
- secrecy request
- payment request
- password or MFA request
- unexpected QR code
- unknown callback number
  |
  +--------------------------+
  |                          |
 NO                         YES
  |                          |
  v                          v
Check context and          Do not follow the request
business process            immediately
  |                          |
  |                          v
  |                  Can the request be verified
  |                  through an independent channel?
  |                          |
  |                +---------+---------+
  |                |                   |
  |               YES                 NO
  |                |                   |
  |                v                   v
  |           SUSPICIOUS           MALICIOUS
  |           Warn User            Block and Escalate
  |           and Verify
  |
  v
Can the message be confirmed through an official channel?
  |
  +--------------------------+
  |                          |
 YES                        NO
  |                          |
  v                          v
SAFE                      SUSPICIOUS
Close after               Warn User
normal verification       and Verify
```

---

# 2. Sender and Header Decision

```text
Check the display name
        |
        v
Open the full email header
        |
        v
Compare:
- From
- Reply-To
- Return-Path
        |
        v
Do all addresses use the expected domain?
        |
     +--+--+
     |     |
    YES    NO
     |     |
     v     v
Continue  Suspicious or Malicious
analysis  Escalate for review
```

---

# 3. URL Decision

```text
A link is present
        |
        v
Do not click
        |
        v
Inspect the complete URL
        |
        v
Is the root domain correct?
        |
     +--+--+
     |     |
    YES    NO
     |     |
     v     v
Check    MALICIOUS
context  Block and Escalate
     |
     v
Does the URL use:
- many subdomains?
- misspelled brand names?
- similar-looking characters?
- security words added to a brand?
- a shortener?
- a raw IP address?
- HTTP instead of HTTPS?
        |
     +--+--+
     |     |
    NO    YES
     |     |
     v     v
Continue  SUSPICIOUS
analysis  Verify independently
```

---

# 4. Attachment Decision

```text
An attachment is present
        |
        v
Was the attachment expected?
        |
     +--+--+
     |     |
    YES    NO
     |     |
     v     v
Check    SUSPICIOUS
type     Do not open
     |
     v
Is the file type unusual or dangerous?
Examples:
.exe, .js, .scr, .html, .zip, .rar, .iso
        |
     +--+--+
     |     |
    NO    YES
     |     |
     v     v
Verify   MALICIOUS INDICATOR
sender   Block and Escalate
before
opening
```

---

# 5. Sensitive Request Decision

```text
Does the message request:
- a password?
- an MFA code?
- payment details?
- a wire transfer?
- confidential information?
        |
     +--+--+
     |     |
    NO    YES
     |     |
     v     v
Continue  Do not comply
analysis       |
               v
        Verify through a separate
        official channel
               |
          +----+----+
          |         |
       Confirmed  Not Confirmed
          |         |
          v         v
      Follow      MALICIOUS
      normal      Block and Escalate
      procedure
```

---

# 6. Multi-Channel Decision

```text
Does the message include:
- a QR code?
- an unknown phone number?
- a voicemail follow-up?
- repeated MFA prompts?
- an urgent audio or video request?
        |
     +--+--+
     |     |
    NO    YES
     |     |
     v     v
Continue  Stop interaction
analysis       |
               v
        Verify using an independent
        official channel
```

---

# 7. Final Action Table

| Classification | Meaning | Required Action |
|---|---|---|
| **SAFE** | The message is expected, the sender is confirmed, and no major red flag is present. | Close the triage after normal verification. |
| **SUSPICIOUS** | The message contains one or more anomalies, but malicious intent is not fully confirmed. | Warn the user and verify independently. |
| **MALICIOUS** | The message clearly uses deception, unsafe links, dangerous attachments, credential requests, financial fraud, or impersonation. | Block the message and escalate the incident. |

---

# 8. Required Human Response

```text
PAUSE
  |
  v
VERIFY
  |
  v
REPORT
```

## Pause

Stop interacting with the message.

## Verify

Confirm the request through another trusted channel.

## Report

Send the message to the security team using the official reporting process.
