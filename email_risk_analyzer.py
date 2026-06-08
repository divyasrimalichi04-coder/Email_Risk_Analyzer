email_text = input("Enter Email Content: ").lower()

suspicious_keywords = [
    "urgent",
    "click here",
    "verify your account",
    "password",
    "bank details",
    "login",
    "winner",
    "claim prize"
]

risk_found = False

for keyword in suspicious_keywords:
    if keyword in email_text:
        risk_found = True
        break

if risk_found:
    print("⚠ Warning: Suspicious Email Detected!")
else:
    print("✓ Email Appears Safe")