import os
import re
import sys

SUSPICIOUS_WORDS = ["login", "verify", "free", "bank", "password"]


def check_url(url: str) -> dict:
    url = (url or "").strip()
    risk_score = 0
    warnings = []

    if url.startswith("http://"):
        risk_score += 2
        warnings.append("Warning: Insecure HTTP connection!")
    elif url.startswith("https://"):
        warnings.append("HTTPS connection detected.")
    else:
        warnings.append("Warning: Missing http:// or https:// scheme!")

    if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
        risk_score += 3
        warnings.append("Warning: URL uses an IP address!")

    for word in SUSPICIOUS_WORDS:
        if word in url.lower():
            risk_score += 1

    if risk_score <= 1:
        risk_level = "Low"
    elif risk_score <= 4:
        risk_level = "Medium"
    else:
        risk_level = "High"

    return {
        "url": url,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "warnings": warnings,
    }


def main() -> None:
    print("===== SUSPICIOUS URL CHECKER =====")

    url = os.getenv("TARGET_URL")
    if not url and len(sys.argv) > 1:
        url = sys.argv[1]
    if not url and sys.stdin and sys.stdin.isatty():
        url = input("Enter website URL: ").strip()

    if not url:
        raise ValueError(
            "TARGET_URL environment variable or CLI argument is required in non-interactive mode."
        )

    result = check_url(url)
    print("URL:", result["url"])
    print("Risk Score:", result["risk_score"])
    print("Risk Level:", result["risk_level"])
    for warning in result["warnings"]:
        print(warning)


if __name__ == "__main__":
    main()
