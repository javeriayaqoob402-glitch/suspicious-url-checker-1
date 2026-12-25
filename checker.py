import re
print("===== SUSPICIOUS URL CHECKER =====")

url = input("Enter website URL: ")

suspicious_words = ["login", "verify", "free", "bank", "password"]
risk_score = 0

if url.startswith("http://"):
    risk_score += 2

if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
    risk_score += 3

for word in suspicious_words:
    if word in url.lower():
        risk_score += 1


print("Risk Score:", risk_score)
if risk_score <= 1:
    print("Risk Level: Low")
elif risk_score <= 4:
    print("Risk Level: Medium")
else:
    print("Risk Level: High")
if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
    print("Warning: URL uses an IP address!")
if url.startswith("http://"):
    print("Warning: Insecure HTTP connection!")
elif url.startswith("https://"):
    print("HTTPS connection detected.")
if not url.startswith(("http://", "https://")):
    print("Invalid URL! Please enter a valid URL.")
    exit()

found = False

for word in suspicious_words:
    if word in url.lower():
        found = True

if found:
    print("Warning: Suspicious signs detected!")
else:
    print("No obvious suspicious signs found.")
print("==========================")
print("URL CHECKING COMPLETED")
print("==========================")
