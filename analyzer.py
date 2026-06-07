import re
from config import PHISHING_KEYWORDS

def analyze_email(email_text):

    score = 0
    found_keywords = []

    for keyword in PHISHING_KEYWORDS:

        if keyword.lower() in email_text.lower():
            score += 1
            found_keywords.append(keyword)

    urls = re.findall(
        r'https?://\S+',
        email_text
    )

    score += len(urls)

    if score >= 5:
        risk = "HIGH RISK PHISHING"

    elif score >= 2:
        risk = "SUSPICIOUS EMAIL"

    else:
        risk = "LIKELY SAFE"

    return {
        "score": score,
        "urls": len(urls),
        "keywords": found_keywords,
        "risk": risk
    }