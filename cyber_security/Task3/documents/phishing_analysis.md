# Cyber Security Project 3
## Phishing Awareness Analysis

**Student Name:** [Enter your name]  
**Batch:** 2026  
**Organization:** DecodeLabs  
**Project:** Phishing Awareness Analysis  

---

## 1. Project Objective

The objective of this project is to analyze sample emails or messages and identify possible phishing attempts.

The analysis focuses on:

- suspicious links and domains;
- suspicious words and psychological triggers;
- sender and identity anomalies;
- unusual attachments;
- requests for sensitive information;
- the final classification of each message as **Safe**, **Suspicious**, or **Malicious**.

The project follows the human firewall rule:

> **Pause — Verify — Report**

---

## 2. Analysis Method

Each message is examined in three stages.

### Stage 1: Input — The Bait

The first stage identifies how the message is delivered and what disguise is used.

Examples include:

- mass phishing;
- spear phishing;
- whaling;
- smishing;
- vishing;
- quishing;
- search engine phishing;
- business email compromise.

### Stage 2: Process — The Psychology

The second stage identifies the psychological trigger used to influence the user.

The main triggers are:

- **Authority:** the attacker pretends to be a CEO, manager, bank, IT support agent, or government official;
- **Urgency:** the attacker creates artificial time pressure;
- **Curiosity:** the attacker tries to make the user open an unexpected message or file;
- **Fear or greed:** the attacker threatens negative consequences or promises an unexpected reward.

### Stage 3: Output — The Defense

The final stage decides the correct response:

- **Safe → Close**
- **Suspicious → Warn User**
- **Malicious → Block and Escalate**

---

# 3. Sample Email Analysis

## Sample 1 — Safe Internal Project Update

### File

```text
samples/email_1_safe.txt
```

### Suspicious Links or Keywords

No suspicious link is present.

The message contains the words **“No Immediate Action”**, which reduce urgency rather than create pressure.

### Red Flags Found

No major red flag was found.

### Why the Message Appears Safe

- The sender uses a normal organizational address.
- The message does not request a password, MFA code, payment, or personal information.
- The attachment is a normal PDF file.
- The sender recommends using the company directory for verification.
- The message does not create fear, urgency, or secrecy.

### Classification

**SAFE**

### Recommended Action

Verify the sender normally and close the triage.

---

## Sample 2 — Suspicious Password Reset Message

### File

```text
samples/email_2_suspicious.txt
```

### Suspicious Links or Keywords

Suspicious keywords:

- “Action Required”
- “Password”
- “Expires Soon”

Suspicious link:

```text
https://company-security.example/reset
```

### Red Flags Found

1. The message creates moderate urgency.
2. It uses an IT security identity.
3. It asks the user to follow a password-related link.
4. The domain must be checked because it may only look similar to the real company domain.

### Why the Message Is Suspicious

Password reset messages are frequently used in phishing attacks. The message may be legitimate, but the user should not trust the link only because it contains words such as “company” and “security.”

The user should confirm the request through an independent channel, such as the official company directory or the official website typed manually.

### Classification

**SUSPICIOUS**

### Recommended Action

Do not click immediately. Verify the request through the official help desk. Warn the user if the domain is not confirmed.

---

## Sample 3 — Malicious Microsoft Account Alert

### File

```text
samples/email_3_microsoft_phishing.txt
```

### Suspicious Links or Keywords

Suspicious keywords:

- “URGENT”
- “Account Will Be Suspended”
- “Within 24 Hours”
- “Verify Your Account”
- “Immediately”
- “Click Here”

Suspicious link:

```text
http://microsoft.com.account-security.login-update.example/verify
```

Suspicious attachment:

```text
Verification_Account.html
```

### Red Flags Found

1. **Sender-domain mismatch**  
   The display name says “Microsoft Security,” but the sender domain is not the official Microsoft domain.

2. **Artificial urgency**  
   The message creates a 24-hour deadline.

3. **Fear trigger**  
   The message threatens account suspension.

4. **Nested subdomain trap**  
   The word `microsoft.com` appears inside the address, but it is not the true root domain.

5. **Trust-related words in the domain**  
   The URL contains words such as `account`, `security`, `login`, and `update`.

6. **No HTTPS**  
   The URL begins with `http://`.

7. **Dangerous attachment**  
   The message includes an unexpected HTML attachment.

8. **Credential-harvesting scenario**  
   The message attempts to send the user to a fake verification page.

### Why the Message Is Unsafe

The message combines technical deception and psychological manipulation. It impersonates a trusted company, creates urgency, threatens the user, and uses a misleading URL.

The domain must be read from right to left. The trusted name `microsoft.com` is only part of a subdomain. It does not prove that Microsoft owns the website.

The HTML attachment may also open a fake sign-in form.

### Classification

**MALICIOUS**

### Recommended Action

Do not click the link and do not open the attachment. Block the message, report the sender, and escalate the incident to the security team.

---

## Sample 4 — Malicious Executive Wire Transfer Request

### File

```text
samples/email_4_executive_fraud.txt
```

### Suspicious Links or Keywords

Suspicious keywords:

- “Chief Executive Officer”
- “Strictly Confidential”
- “Urgent”
- “Wire Transfer”
- “Do Not Contact Anyone Else”

No link is required for this attack because the attacker is trying to manipulate the victim directly.

### Red Flags Found

1. Executive authority is used to pressure the employee.
2. The message requests an urgent financial action.
3. The sender asks for secrecy.
4. The message prevents independent verification.
5. The sender domain does not prove that the message comes from the real executive.

### Why the Message Is Unsafe

This message is an example of executive impersonation or business email compromise. The attacker uses authority, urgency, and secrecy to bypass normal financial controls.

A legitimate executive request should still be confirmed through a separate trusted channel.

### Classification

**MALICIOUS**

### Recommended Action

Do not process the transfer. Contact the executive or finance department using a known phone number. Report and escalate the message.

---

## Sample 5 — Malicious QR Code Account Recovery Message

### File

```text
samples/email_5_qr_phishing.txt
```

### Suspicious Links or Keywords

Suspicious keywords:

- “Immediate Action Required”
- “Secure Your Account”
- “Account Suspension”
- “Scan the QR Code”

### Red Flags Found

1. The message uses urgency and fear.
2. It contains an unsolicited QR code request.
3. A QR code can hide the destination from normal desktop URL inspection.
4. The sender domain only imitates a Google account domain.
5. The user is pressured to move from email to a mobile device.

### Why the Message Is Unsafe

This is a quishing scenario. A QR code may lead to a fake sign-in page. The user cannot easily inspect the complete destination before scanning.

### Classification

**MALICIOUS**

### Recommended Action

Do not scan the QR code. Report the message and access the account only through the official website or application.

---

# 4. Summary of Results

| Sample | Main Technique | Classification | Final Action |
|---|---|---|---|
| Safe Internal Update | Normal business communication | Safe | Close |
| Password Reset Message | Possible credential phishing | Suspicious | Warn User and Verify |
| Microsoft Account Alert | Domain spoofing and credential theft | Malicious | Block and Escalate |
| Executive Transfer Request | Business email compromise | Malicious | Block and Escalate |
| QR Code Recovery Message | Quishing | Malicious | Block and Escalate |

---

# 5. Main Lessons Learned

The analysis shows that phishing messages often combine several elements:

- a trusted identity;
- a suspicious sender address;
- a deceptive domain;
- urgency;
- authority;
- fear;
- secrecy;
- requests for credentials or money;
- unexpected attachments;
- QR codes or telephone callbacks.

A message should not be trusted only because it uses a familiar name or logo.

The safest response is:

1. **Pause** before interacting with the message.
2. **Verify** the request through an independent channel.
3. **Report** the message to the security team.

---

# 6. Conclusion

Phishing attacks exploit the gap between technical controls and human reaction. A user can reduce the risk by checking the sender, examining the real domain, identifying psychological pressure, avoiding unexpected links or attachments, and reporting suspicious communication.

This project demonstrates a simple and repeatable triage process for classifying incoming messages as Safe, Suspicious, or Malicious.
