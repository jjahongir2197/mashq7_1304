from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def grades():

    grades = [95, 82, 74, 60, 45, 88, 91]

    results = []

    for g in grades:

        if g >= 90:
            letter = "A"

        elif g >= 70:
            letter = "B"

        elif g >= 50:
            letter = "C"

        else:
            letter = "F"

        results.append({

            "grade": g,
            "letter": letter

        })

    return render_template(
        "index.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
