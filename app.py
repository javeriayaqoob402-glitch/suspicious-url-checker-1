import re
from flask import Flask, request
from words import suspicious_words

app = Flask("app")
FORM = '<h2>Suspicious URL Checker</h2><form method="post"><input name="url" size="40"> <button>Check</button></form>'

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return FORM
    url = request.form["url"].strip()
    if not url.startswith(("http://", "https://")):
        return FORM + "<p>Invalid URL!</p>"
    score = 0
    notes = []
    if url.startswith("http://"):
        score += 2
        notes.append("Insecure HTTP connection!")
    if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
        score += 3
        notes.append("URL uses an IP address!")
    found = [w for w in suspicious_words if w in url.lower()]
    score += len(found)
    if found:
        notes.append("Suspicious words detected!")
    level = "Low" if score <= 1 else "Medium" if score <= 4 else "High"
    return FORM + f"<p>Risk Score: {score}<br>Risk Level: {level}<br>" + "<br>".join(notes) + "</p>"

app.run(host="0.0.0.0", port=5000)
