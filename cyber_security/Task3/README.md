# Phishing Awareness Analysis

## DecodeLabs Cyber Security — Project 3

This project analyzes sample emails and messages to identify phishing indicators.

It detects:

- suspicious words;
- sender-domain mismatches;
- deceptive URLs;
- nested subdomains;
- risky attachment extensions;
- authority, urgency, fear, and secrecy;
- requests for passwords, MFA codes, payments, or confidential information.

The program classifies each message as:

- **SAFE**
- **SUSPICIOUS**
- **MALICIOUS**

---

## Project Structure

```text
Cyber_Security_Project_3/
│
├── phishing_analyzer.py
│
├── samples/
│   ├── email_1_safe.txt
│   ├── email_2_suspicious.txt
│   ├── email_3_microsoft_phishing.txt
│   ├── email_4_executive_fraud.txt
│   └── email_5_qr_phishing.txt
│
├── documents/
│   ├── phishing_analysis.md
│   ├── red_flag_checklist.md
│   ├── decision_tree.md
│   └── implementation_notes.md
│
└── README.md
```

---

## Requirements

- Python 3.10 or newer
- Visual Studio Code
- No external Python package is required

---

## How to Run the Project in VS Code

1. Open the `Cyber_Security_Project_3` folder in VS Code.
2. Open `phishing_analyzer.py`.
3. Click the **Run Python File** button in the upper-right corner.
4. A graphical file-selection window will open.
5. Open the `samples` folder.
6. Select one of the `.txt` sample files.
7. Read the classification and red flags in the VS Code terminal.

---

## Suggested Test Order

1. `email_1_safe.txt`
2. `email_2_suspicious.txt`
3. `email_3_microsoft_phishing.txt`
4. `email_4_executive_fraud.txt`
5. `email_5_qr_phishing.txt`

Expected classifications:

| Sample | Expected Result |
|---|---|
| `email_1_safe.txt` | SAFE |
| `email_2_suspicious.txt` | SUSPICIOUS |
| `email_3_microsoft_phishing.txt` | MALICIOUS |
| `email_4_executive_fraud.txt` | MALICIOUS |
| `email_5_qr_phishing.txt` | MALICIOUS |

---

## Safety

The program performs static text analysis only.

It does not:

- open URLs;
- execute attachments;
- send messages;
- connect to external websites;
- request real passwords or credentials.

All domains used in the samples end in `.example`, which is reserved for documentation and training.

---

## Human Firewall Rule

```text
PAUSE → VERIFY → REPORT
```

### Pause

Do not click, reply, scan, approve, pay, or open an unexpected attachment.

### Verify

Use an independent official channel.

### Report

Send the suspicious message to the security team.

---

## Final Actions

| Classification | Action |
|---|---|
| SAFE | Close after normal verification |
| SUSPICIOUS | Warn the user and verify independently |
| MALICIOUS | Block and escalate |
