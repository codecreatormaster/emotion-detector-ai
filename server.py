"""
server.py
-----------
Flask app that serves the emotion-detection web page (templates/index.html)
and exposes a /emotionDetector endpoint that static/mywebscript.js calls
when the user clicks "Run Sentiment Analysis".

Run:
    python server.py
Then visit:
    http://localhost:5000
"""

from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def emo_detector():
    text_to_analyze = request.args.get("textToAnalyze", "")

    if not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is 'anger': {}, "
        "'disgust': {}, 'fear': {}, 'joy': {} and 'sadness': {}. "
        "The dominant emotion is {}.".format(
            response["anger"],
            response["disgust"],
            response["fear"],
            response["joy"],
            response["sadness"],
            response["dominant_emotion"],
        )
    )


@app.route("/")
def render_index_page():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
