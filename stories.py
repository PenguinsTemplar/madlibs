"""Madlibs Stories."""


class Story:
    """Madlibs story.

    To  make a story, pass a list of prompts, and the text
    of the template.

        >>> s = Story(["noun", "verb"],
        ...     "I love to {verb} a good {noun}.")

    To generate text from a story, pass in a dictionary-like thing
    of {prompt: answer, promp:answer):

        >>> ans = {"verb": "eat", "noun": "mango"}
        >>> s.generate(ans)
        'I love to eat a good mango.'
    """

    def __init__(self, story_id, title, words, text):
        """Create story with words and template text."""
        self.story_id = story_id
        self.title = title
        self.prompts = words
        self.template = text

    def generate(self, answers):
        """Substitute answers into text."""

        text = self.template

        for key, val in answers.items():
            text = text.replace("{" + key + "}", val)

        return text


# a dictionary of stories
stories = {
    "once_upon_a_time": Story(
        story_id="once_upon_a_time",
        title="Once Upon a Time",
        words=["place", "noun", "verb", "adjective", "plural_noun"],
        text="""Once upon a time in a long-ago {place}, there lived a
               large {adjective} {noun}. It loved to {verb} {plural_noun}.""",
    ),
    "space_adventure": Story(
        story_id="space_adventure",
        title="Space Adventure",
        words=["planet", "job", "plural_noun", "verb_ing"],
        text="""A brave astronaut from {planet} got a new {job}.
               They saw {plural_noun} {verb_ing} through space.""",
    ),
    "city_life": Story(
        story_id="city_life",
        title="City Life",
        words=["city", "animal", "adj1", "adj2", "noun"],
        text="""Living in {city}, I once saw a {adj1} {animal} in a {adj2} {noun}.
               It was a very strange sight.""",
    ),
}
# Here's a story to get you started


# story = Story(
#     ["place", "noun", "verb", "adjective", "plural_noun"],
#     """Once upon a time in a long-ago {place}, there lived a
#        large {adjective} {noun}. It loved to {verb} {plural_noun}.""",
# )
