# 📩 ScamShield Message Detector

Paste a suspicious SMS, WhatsApp or Facebook message and get a scam-risk score with reasons — tuned for Bengali + English OTP, bKash/Nagad, prize and job scams.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Copyright](https://img.shields.io/badge/Copyright-All%20Rights%20Reserved-red?style=for-the-badge)

## ✨ Detects
- OTP/PIN/password requests
- Prize, lottery and free-money bait
- Urgency and account-blocking threats
- Suspicious links and payment pressure
- Bengali scam phrases (বিকাশ, নগদ, ওটিপি, পুরস্কার, অ্যাকাউন্ট বন্ধ)

## 🚀 Usage
```bash
python scamshield.py "Your account will be blocked. Send OTP now: http://bit.ly/x"
python scamshield.py --json "অভিনন্দন! পুরস্কার পেতে ওটিপি পাঠান"
```

> Never share OTP, PIN or password with anyone — no bank or mobile-banking company will ask for it.

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```

Made by **Abu Talha — Cyber Solution BD**


## 📘 Run Guide / চালানোর গাইডলাইন

### Requirements
- Python 3.10 or newer
- No extra packages to install (standard library only)

### Step 1 — Download
Click **Code → Download ZIP** on GitHub, then unzip the folder. Or clone:
```bash
git clone <this-repository-url>
cd <repository-folder>
```

### Step 2 — Run
Use the exact command in the **Usage** section above. On Windows use `python`, on Mac/Linux/Termux use `python3` if `python` does not work.

### Step 3 — Test (optional, proves it works)
```bash
python -m unittest discover -s tests -v
```
All tests should show **OK**.

### Troubleshooting
- **Python not found:** install Python from python.org and tick “Add Python to PATH”.
- **Permission error:** run from your own user folder, not a system folder.
- **Network tools:** check internet connection and that the website/API is online.
- **Safety:** only scan/test your own website, app, files or systems you have written permission to test.

### সাহায্য
সমস্যা হলে GitHub-এ Issue খুলুন: https://github.com/talha441

## © Copyright
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.** Copying, reusing, modifying, distributing or selling this code without written permission is prohibited.

## 📖 বিস্তারিত গাইডলাইন / Detailed Guideline

### আগে যা install লাগবে / Prerequisites
- **Python 3.10+** — computer: https://www.python.org/downloads/ ; মোবাইলে Termux (F-Droid থেকে), তারপর:
```bash
pkg install python git -y
```
- আর কোনো package লাগবে না (standard library only), যদি উপরে অন্য কিছু না বলা থাকে।

### Step 1 — Download
```bash
git clone https://github.com/talha441/scamshield-message-detector.git
```

### Step 2 — Folder-এ ঢোকো
```bash
cd scamshield-message-detector
```

### Step 3 — Run করো
```bash
python scamshield.py --help
```
Help দেখে নিজের দরকারমতো command দাও। উপরের Usage-এ ready example দেওয়া আছে। Windows-এ `python`, Mac/Linux/Termux-এ কাজ না করলে `python3`।

### Step 4 — Test
```bash
python -m unittest discover -s tests -v
```
`OK` আসলে সব ঠিক।

### সমস্যা হলে / Troubleshooting
- `python not found` → Python install করো; Termux-এ `pkg install python -y`
- `git not found` → Termux-এ `pkg install git -y`; computer-এ https://git-scm.com
- তবু সমস্যা হলে এই repo-র **Issues**-এ screenshot দিয়ে লেখো।
