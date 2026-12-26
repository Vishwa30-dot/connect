from flask import Flask, request, render_template_string
from datetime import datetime, date
import calendar

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Flask Age Calculator</title>
    <style>
        body {
            background-color: #121212;
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
            font-family: Arial, sans-serif;
        }
        .card {
            background: #1e1e1e;
            padding: 30px;
            border-radius: 10px;
            border: 1px solid #333;
            width: 350px;
            text-align: center;
        }
        input[type="date"] {
            width: 90%;
            padding: 10px;
            margin: 15px 0;
            border-radius: 5px;
            border: 1px solid #444;
            background: #2b2b2b;
            color: #fff;
            font-size: 16px;
        }
        button {
            width: 96%;
            padding: 10px;
            background-color: #007bff;
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover { background-color: #0056b3; }
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #262626;
            border-radius: 6px;
            font-size: 18px;
            color: #4caf50;
        }
        .error {
            margin-top: 20px;
            color: #ff5252;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Age Calculator</h2>
        <form method="POST">
            <label for="dob">Select Date of Birth:</label>
            <input type="date" id="dob" name="dob" value="{{ dob }}" required>
            <button type="submit">Calculate Age</button>
        </form>

        {% if age %}
            <div class="result">
                <strong>{{ age.years }}</strong> Years,
                <strong>{{ age.months }}</strong> Months,
                <strong>{{ age.days }}</strong> Days
            </div>
        {% endif %}

        {% if error %}
            <div class="error">{{ error }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

def calculate_exact_age(born):
    today = date.today()
    if born > today:
        return None

    years = today.year - born.year
    months = today.month - born.month
    days = today.day - born.day

    if days < 0:
        months -= 1
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month > 1 else today.year - 1
        days += calendar.monthrange(prev_year, prev_month)[1]

    if months < 0:
        years -= 1
        months += 12

    return {"years": years, "months": months, "days": days}

@app.route("/", methods=["GET", "POST"])
def home():
    age = None
    error = None
    dob_str = ""

    if request.method == "POST":
        dob_str = request.form.get("dob", "")
        try:
            born = datetime.strptime(dob_str, "%Y-%m-%d").date()
            age = calculate_exact_age(born)
            if age is None:
                error = "Date of birth cannot be in the future."
        except ValueError:
            error = "Please enter a valid date."

    return render_template_string(HTML_TEMPLATE, age=age, error=error, dob=dob_str)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
