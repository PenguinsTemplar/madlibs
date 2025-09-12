from flask import Flask, request, render_template
from random import randint, choice, sample
from flask_debugtoolbar import DebugToolbarExtension

app = Flask(__name__)
app.config["SECRET_KEY"] = "penguinsarethebest1563"
app.config["DEBUG_TB_ENABLED"] = True

debug = DebugToolbarExtension(app)


@app.route("/")
def word_form():
    return render_template("index.html")


@app.route("/lucky")
def lucky_number():
    num = randint(1, 10)
    return render_template("lucky.html", lucky_num=num, msg="you are so lucky!")


@app.route("/form_2")
def show_form_2():
    return render_template("form_2.html")


@app.route("/spell/<word>")
def spell_word(word):
    caps_word = word.upper()
    return render_template("spell_word.html", word=caps_word)


COMPLIMENTS = [
    "nifty",
    "swell",
    "bodacious",
    "ill",
    "rad",
    "notorious",
    "vivacious",
    "divine",
]


@app.route("/greet_2")
def get_greeting_2():
    username = request.args["username"]
    wants = request.args.get("wants_compliments")
    nice_things = sample(COMPLIMENTS, 3)
    return render_template(
        "greet_2.html",
        username=username,
        wants_compliments=wants,
        compliments=nice_things,
    )


if __name__ == "__main__":
    app.run(debug=True)
