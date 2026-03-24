from flask import Flask, render_template, request

app = Flask(__name__)

# 5 Paragraphs for typing test
paragraphs = [

    """The quick brown fox jumps over the lazy dog.
This sentence contains every letter in the English alphabet.
Typing it improves your speed and accuracy.""",

    """Practice makes a person perfect.
Typing regularly helps improve speed.
Accuracy is more important than speed.""",

    """Technology is changing the world rapidly.
Learning programming improves problem solving skills.
Consistency leads to success.""",

    """Education is the most powerful weapon.
It helps people grow and develop new skills.
Hard work and dedication always lead to success.""",

    """Health is wealth.
Regular exercise and healthy food improve your life.
Discipline is the key to maintaining good health."""
]


@app.route('/')
def index():
    return render_template('index.html', paragraphs=paragraphs)


@app.route('/result', methods=['POST'])
def result():

    original_text = request.form.get('paragraph', '')
    typed_text = request.form.get('typed_text', '')
    time_taken = request.form.get('time_taken', '0')

    try:
        time_taken = float(time_taken)
    except:
        time_taken = 0

    # WPM Calculation
    characters = len(typed_text)

    if time_taken > 0:
        minutes = time_taken / 60
        wpm = (characters / 5) / minutes
    else:
        wpm = 0

    # Accuracy Calculation
    correct_chars = 0
    total_chars = len(original_text)

    for i in range(min(len(original_text), len(typed_text))):
        if original_text[i] == typed_text[i]:
            correct_chars += 1

    if total_chars > 0:
        accuracy = (correct_chars / total_chars) * 100
    else:
        accuracy = 0

    return render_template(
        'result.html',
        time_taken=round(time_taken, 2),
        wpm=round(wpm, 2),
        accuracy=round(accuracy, 2)
    )


if __name__ == '__main__':
    app.run(debug=True)