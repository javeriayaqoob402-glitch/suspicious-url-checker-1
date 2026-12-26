from flask import Flask, request, render_template_string
from checker import check_url

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Suspicious URL Checker</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f2f5;
            text-align: center;
            padding: 50px;
        }

        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            max-width: 500px;
            margin: auto;
        }

        input {
            padding: 12px;
            width: 80%;
        }

        button {
            padding: 12px 25px;
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }

        .safe-box {
            margin-top: 20px;
            padding: 15px;
            border-radius: 8px;
            background: #dcfce7;
            color: #166534;
        }

        .warn-box {
            margin-top: 20px;
            padding: 15px;
            border-radius: 8px;
            background: #fef9c3;
            color: #854d0e;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>Suspicious URL Checker</h1>

        <form method="POST">
            <input type="text" name="url"
                   placeholder="Enter website URL" required>
            <br><br>
            <button type="submit">Check URL</button>
        </form>

        {% if checked_url %}
            <p><strong>URL:</strong> {{ checked_url }}</p>

            {% if is_safe %}
                <div class="safe-box">
                    <h2>Successful</h2>
                    <p>Tum isay khol sakte ho.</p>
                    <p>{{ result }}</p>
                </div>
            {% else %}
                <div class="warn-box">
                    <h2>Result: {{ result }}</h2>
                    {% for reason in reasons %}
                        <p>{{ reason }}</p>
                    {% endfor %}
                </div>
            {% endif %}
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    checked_url = None
    result = None
    reasons = []
    is_safe = False

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url:
            data = check_url(url)
            checked_url = data.get("url", url)
            score = data.get("risk_score", 0)
            level = data.get("risk_level", "Unknown")
            reasons = list(data.get("warnings", []))

            # Suspicious keywords ki reason bhi list mein dikhane ke liye
            if level != "Low" and not any("keyword" in r.lower() or "suspicious" in r.lower() for r in reasons):
                if score > (2 if url.startswith("http://") else 0) + (3 if "://" in url and url.split("://", 1)[1].split("/")[0].replace(".", "").isdigit() else 0):
                    reasons.append("Warning: Suspicious keyword detected in URL!")

            result = f"{level} (Score: {score})"
            has_warning = any("warning" in r.lower() or "missing" in r.lower() for r in reasons)
            is_safe = (level == "Low" and not has_warning)

    return render_template_string(
        HTML,
        checked_url=checked_url,
        result=result,
        reasons=reasons,
        is_safe=is_safe
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
