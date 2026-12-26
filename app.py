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

        {% if result %}
            <p><strong>URL:</strong> {{ checked_url }}</p>
            <h2>Result: {{ result }}</h2>
            {% for reason in reasons %}
                <p>{{ reason }}</p>
            {% endfor %}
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

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url:
            data = check_url(url)
            checked_url = data.get("url", url)
            result = f"{data.get('risk_level', 'Unknown')} (Score: {data.get('risk_score', 0)})"
            reasons = data.get("warnings", [])

    return render_template_string(
        HTML,
        checked_url=checked_url,
        result=result,
        reasons=reasons
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
