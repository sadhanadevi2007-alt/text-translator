from flask import Flask, render_template, request
from translator import translate_text
from language import LANGUAGES

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""

    if request.method == "POST":

        text = request.form["text"]
        source = request.form["source"]
        target = request.form["target"]

        translated_text = translate_text(text, source, target)

    return render_template(
        "index.html",
        languages=LANGUAGES,
        translated=translated_text
    )

if __name__ == "__main__":
    app.run(debug=True)