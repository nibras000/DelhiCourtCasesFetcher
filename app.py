from flask import Flask, render_template, request
from scraper_playwright import fetch_case_data_playwright

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/fetch", methods=["POST"])
def fetch():
    case_type = request.form["case_type"]
    case_number = request.form["case_number"]
    filing_year = request.form["filing_year"]

    try:
        result, status = fetch_case_data_playwright(case_type, case_number, filing_year)
        return render_template("index.html", result=result)
    except Exception as e:
        print("[ERROR]", e)
        return render_template("index.html", result=None, error=str(e))

if __name__ == "__main__":
    app.run(debug=True)