# 📩 ScamShield Message Detector

Paste a suspicious SMS, WhatsApp or Facebook message and get a scam-risk score with reasons — tuned for Bengali + English OTP, bKash/Nagad, prize and job scams.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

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
