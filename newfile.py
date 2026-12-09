from flask import Flask, render_template_string, request
from duckduckgo_search import DDGS

app = Flask("my_app")

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ربات جستجوگر</title>
    <style>
        body { font-family: Tahoma; background-color: #1e1e1e; color: white; text-align: center; padding: 20px; }
        input { padding: 10px; width: 80%; font-size: 18px; border-radius: 5px; border: none; margin-bottom: 10px; }
        button { padding: 10px 20px; font-size: 18px; background-color: #007BFF; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .result { margin-top: 30px; background-color: #2d2d2d; padding: 20px; border-radius: 10px; text-align: right; }
    </style>
</head>
<body>
    <h1>سلام! من ربات جستجوگرم</h1>
    <form method="POST">
        <input type="text" name="question" placeholder="سوالت رو بپرس..." required>
        <br>
        <button type="submit">جستجو کن</button>
    </form>
    {% if answer %}
    <div class="result">
        <strong>جواب:</strong><br>
        {{ answer }}
    </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    if request.method == "POST":
        question = request.form.get("question")
        if question:
            try:
                with DDGS() as ddgs:
                    results = list(ddgs.text(question, max_results=1))
                    if results:
                        answer = results[0]['body']
                    else:
                        answer = "متاسفانه جوابی پیدا نکردم!"
            except Exception as e:
                answer = f"ارور داد: {e}"
    return render_template_string(HTML, answer=answer)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)