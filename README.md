# Emotion Detector

A Flask web app that analyzes a block of text and detects the emotion behind
it — anger, disgust, fear, joy, or sadness — using IBM Watson NLP's
Embeddable AI library, and displays the result on a simple web page.

## How it works

1. The user types a sentence into the web page (`templates/index.html`) and
   clicks "Run Sentiment Analysis"
2. JavaScript (`static/mywebscript.js`) sends that text to the Flask
   backend's `/emotionDetector` endpoint
3. The backend (`EmotionDetection/emotion_detection.py`) sends the text to
   Watson NLP's EmotionPredict service, which returns a score for each of
   five emotions
4. The backend determines the dominant (highest-scoring) emotion and
   returns a formatted response, which is displayed back on the page
5. Blank or invalid input is handled gracefully with a clear error message
   instead of a crash

## Project structure

```
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py   # Calls Watson NLP, parses the response
├── static/
│   └── mywebscript.js         # Front-end logic (calls the API endpoint)
├── templates/
│   └── index.html             # The web page
├── server.py                  # Flask app and routes
├── test_emotion_detection.py  # Unit tests (mocked Watson responses)
└── requirements.txt
```

## Important dependency note

The emotion-detection call in this project depends on IBM Watson NLP's
Embeddable AI runtime, which is provided by IBM Skills Network's cloud lab
environment (as part of the IBM AI Developer Professional Certificate).
That means:

- **Running the tests works anywhere** — `test_emotion_detection.py` uses
  mocked responses, so it runs without needing live access to Watson.
- **Running the live app** (`python server.py` and actually clicking "Run
  Sentiment Analysis") requires access to that Watson NLP runtime, which
  is only available inside the Skills Network lab environment.

This is documented here for transparency rather than presenting it as a
fully standalone app — the architecture, API design, and error handling
are all real, testable work; the live API dependency is specific to the
course infrastructure it was built in.

## Running the tests

```bash
pip install -r requirements.txt
python -m unittest test_emotion_detection.py -v
```

## Running the app (inside the Skills Network lab environment)

```bash
pip install -r requirements.txt
python server.py
```
Then visit `http://localhost:5000`.

## Tech used

Python, Flask, the `requests` library, IBM Watson NLP (Embeddable AI),
HTML/JavaScript/Bootstrap for the front end, `unittest.mock` for testing.

## What I learned building this

- Integrating a third-party AI/NLP service into a web application
- Designing a REST endpoint that a front-end can call asynchronously
- Handling edge cases (blank input) gracefully instead of letting the app crash
- Writing tests for code that depends on an external API, using mocks so
  the test suite doesn't require live network access or credentials
