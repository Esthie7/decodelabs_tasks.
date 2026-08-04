# Cyber Security Project 3
## Phishing Red Flag Checklist

**Purpose:** This checklist helps a non-expert user examine a suspicious email or message before clicking a link, opening an attachment, scanning a QR code, calling a telephone number, sharing information, or approving a payment.

---

# 1. Sender and Header Checks

Mark **Yes** when a red flag is present.

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 1 | Does the display name show a trusted person or company, but the real email address uses another domain? | | |
| 2 | Is the sender address from a free or unusual email service? | | |
| 3 | Is the sender domain misspelled or slightly different from the real domain? | | |
| 4 | Does the message claim to come from a CEO, manager, IT support, bank, or government agency? | | |
| 5 | Is the Reply-To address different from the From address? | | |
| 6 | Does the Return-Path differ from the visible sender address? | | |
| 7 | Does the message appear to be part of a fake forwarded conversation? | | |

## Header Verification Procedure

1. Open the full email header.
2. Compare the following fields:
   - `From`
   - `Reply-To`
   - `Return-Path`
3. Check whether the domains match the claimed organization.
4. Do not trust only the displayed sender name.
5. Escalate the message when the identity cannot be confirmed.

---

# 2. URL and Domain Checks

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 8 | Does the visible text of the link differ from the real destination? | | |
| 9 | Does the URL use a shortened link? | | |
| 10 | Does the URL use a raw IP address instead of a normal domain? | | |
| 11 | Does the URL contain many nested subdomains? | | |
| 12 | Is a trusted brand name used only in the subdomain? | | |
| 13 | Does the domain contain words such as `login`, `secure`, `verify`, `support`, or `update`? | | |
| 14 | Is the brand name misspelled? | | |
| 15 | Does the domain use characters that look similar to normal letters? | | |
| 16 | Does the domain add security-related words to a trusted brand name? | | |
| 17 | Does the URL begin with `http://` instead of `https://`? | | |
| 18 | Does the URL contain the `@` character? | | |
| 19 | Is the destination hidden inside a QR code? | | |

## How to Identify the True Domain

Read the domain from right to left.

Example:

```text
www.decodelabs.tech.login-update.example
```

The trusted words `decodelabs.tech` appear only as a subdomain.

The true root domain in this training example is:

```text
login-update.example
```

A trusted brand name inside the left side of a longer address does not prove ownership.

---

# 3. Message Content Checks

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 20 | Does the message use words such as “Urgent,” “Immediate Action,” or “Final Warning”? | | |
| 21 | Does it impose a short deadline? | | |
| 22 | Does it threaten account suspension, legal action, or financial loss? | | |
| 23 | Does it promise an unexpected reward or prize? | | |
| 24 | Does it request a password, MFA code, card number, or personal information? | | |
| 25 | Does it request an urgent payment or wire transfer? | | |
| 26 | Does it ask the user to bypass normal procedures? | | |
| 27 | Does it ask the user to keep the request secret? | | |
| 28 | Does it tell the user not to contact anyone else? | | |
| 29 | Does it contain unusual grammar, spelling, tone, or formatting? | | |
| 30 | Is the request unexpected or unrelated to the user’s normal work? | | |

---

# 4. Attachment Checks

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 31 | Is the attachment unexpected? | | |
| 32 | Does the attachment use an unusual extension? | | |
| 33 | Is the attachment an HTML file? | | |
| 34 | Is the attachment a compressed file such as ZIP or RAR? | | |
| 35 | Does the message pressure the user to open the attachment immediately? | | |
| 36 | Does the attachment pretend to be an invoice, password reset, payment notice, or security document? | | |

Examples of potentially dangerous extensions include:

```text
.exe
.js
.scr
.html
.htm
.zip
.rar
.iso
```

---

# 5. Multi-Channel Checks

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 37 | Does the email ask the user to call an unknown telephone number? | | |
| 38 | Does a caller impersonate IT support or a government agency? | | |
| 39 | Does the message contain an unsolicited QR code? | | |
| 40 | Does a voicemail or live call continue the pressure created by the email? | | |
| 41 | Does a video or audio call request an urgent payment or account change? | | |
| 42 | Are repeated MFA approval prompts being sent without the user initiating a login? | | |

---

# 6. Context and Verification Checks

| No. | Check | Yes / No | Notes |
|---:|---|---|---|
| 43 | Was the message unexpected? | | |
| 44 | Can the sender be contacted through a known number or official directory? | | |
| 45 | Can the request be confirmed through the official website or application? | | |
| 46 | Does the sender refuse independent verification? | | |
| 47 | Does the request conflict with normal company procedures? | | |
| 48 | Is the user being pressured to act before verification? | | |

---

# 7. Final Classification

## Safe

Choose **Safe** when:

- the sender and domain are confirmed;
- the request is expected;
- no important red flag is present;
- the message does not request sensitive information or unusual action.

**Action:** Close the triage after normal verification.

## Suspicious

Choose **Suspicious** when:

- one or more anomalies are present;
- the message cannot be confirmed immediately;
- the request may be legitimate but requires independent verification.

**Action:** Do not click. Warn the user and verify through an official channel.

## Malicious

Choose **Malicious** when:

- the sender identity is false;
- the domain is deceptive;
- the message requests credentials, money, or confidential information;
- the message uses strong urgency, secrecy, or threats;
- the link, attachment, QR code, or callback request is clearly unsafe.

**Action:** Block the message, report the sender, and escalate the incident.

---

# 8. Golden Rule

## PAUSE

Stop interacting with the message.

Do not:

- click the link;
- open the attachment;
- scan the QR code;
- call the unknown number;
- approve the MFA request;
- send money;
- share sensitive information.

## VERIFY

Confirm the request through a separate, trusted channel.

Examples:

- call a known number from the official directory;
- type the official website address manually;
- contact the sender through a verified account;
- ask the security or IT team.

## REPORT

Use the official reporting process.

Do not simply delete the message. Reporting helps the security team protect other users.
