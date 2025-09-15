from flask import Flask, render_template, request
from flask_debugtoolbar import DebugToolbarExtension
import random
from stories import stories  # Import the dictionary of stories

app = Flask(__name__)
app.config["SECRET_KEY"] = "penguinsarethebest1563"
app.config["DEBUG_TB_ENABLED"] = True

debug = DebugToolbarExtension(app)


@app.route("/")
def home():
    selected_story_id = random.choice(list(stories.keys()))
    selected_story = stories[selected_story_id]

    return render_template(
        "index.html",
        prompts=selected_story.prompts,
        story_id=selected_story_id,
        story_title=selected_story.title,
    )


@app.route("/story")
def show_story():
    story_id = request.args.get("story_id")
    selected_story = stories.get(story_id)

    answers = {prompt: request.args.get(prompt) for prompt in selected_story.prompts}

    generated_story = selected_story.generate(answers)

    return render_template(
        "story.html", generated_story=generated_story, story_title=selected_story.title
    )


if __name__ == "__main__":
    app.run(debug=True)
