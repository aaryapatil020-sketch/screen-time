from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    result = ""

    if request.method == "POST":
        screen = float(request.form["screen"])
        time = float(request.form["time"])

        score = ((study/8)*70) + ((1-screen/10)*30)

        result = f"Productivity Score: {round(score,2)}%"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)