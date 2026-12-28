#!/usr/bin/env python3
"""ScamShield — Bengali/English scam message detector (offline heuristics)."""
import argparse,json,re,sys
RULES=[(35,["otp","ওটিপি","one-time code","verification code"],"Asks for / mentions an OTP or verification code"),(35,["pin","পিন","password","পাসওয়ার্ড"],"Mentions PIN/password"),(25,["prize","lottery","winner","পুরস্কার","লটারি","অভিনন্দন"],"Prize/lottery bait"),(20,["blocked","suspended","বন্ধ হয়ে যাবে","অ্যাকাউন্ট বন্ধ","last chance","urgent","জরুরি","এখনই"],"Urgency or account-blocking threat"),(18,["bkash","বিকাশ","nagad","নগদ","rocket","রকেট"],"Mobile-banking brand mentioned — verify in the official app"),(18,["free money","earn money","চাকরি","job offer","investment","লাভ"],"Money/job/investment bait"),(15,["send money","টাকা পাঠান","payment করুন","fee দিন"],"Payment pressure")]
def analyze(text):
    low=text.lower(); score=0; reasons=[]
    for pts,words,reason in RULES:
        if any(w in low for w in words): score+=pts; reasons.append(reason)
    urls=re.findall(r"https?://\S+|www\.\S+|bit\.ly/\S+",low)
    if urls: score+=20; reasons.append("Contains a link: "+urls[0])
    if re.search(r"\b01[3-9]\d{8}\b",text): score+=8; reasons.append("Contains a mobile number to contact")
    score=min(100,score); level="High risk — likely scam" if score>=60 else "Suspicious" if score>=30 else "Lower risk"
    return {"score":score,"level":level,"reasons":reasons or ["No common scam signals found. Still verify the sender independently."]}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("message",nargs="+"); ap.add_argument("--json",action="store_true"); a=ap.parse_args(); r=analyze(" ".join(a.message))
    if a.json: print(json.dumps(r,indent=2,ensure_ascii=False))
    else:
        print(f"Risk: {r['score']}/100 — {r['level']}"); [print(" -",x) for x in r['reasons']]
    return 0
if __name__=="__main__": sys.exit(main())
