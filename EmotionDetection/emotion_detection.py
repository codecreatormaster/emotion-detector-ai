"""
emotion_detection.py
-----------------------
Calls IBM Watson NLP's Embeddable AI "EmotionPredict" service to analyze
a block of text and return scores for five emotions -- anger, disgust,
fear, joy, and sadness -- plus the dominant (highest-scoring) emotion.

Dependency note:
    The Watson NLP endpoint used here (sn-watson-emotion.labs.skills.network)
    is a runtime provided by IBM Skills Network's cloud lab environment.
    This function will only get a real response when called from within
    that environment (or another environment with access to an equivalent
    Watson NLP Embeddable AI runtime) -- it is not a public API and will
    fail with a connection error if called from a normal computer without
    that access.
"""

import requests

WATSON_EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/"
    "NlpService/EmotionPredict"
)
MODEL_HEADER = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}


def emotion_detector(text_to_analyze: str) -> dict:
    """
    Send text to Watson NLP and return a dict of emotion scores plus the
    dominant emotion.

    On blank/invalid input, Watson returns HTTP 400, in which case this
    function returns a dict with all values set to None -- the caller
    (server.py) uses that to show a friendly "invalid input" message
    instead of crashing.
    """
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(WATSON_EMOTION_URL, json=input_json, headers=MODEL_HEADER)

    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    response.raise_for_status()
    scores = response.json()["emotionPredictions"][0]["emotion"]

    result = {
        "anger": scores["anger"],
        "disgust": scores["disgust"],
        "fear": scores["fear"],
        "joy": scores["joy"],
        "sadness": scores["sadness"],
    }
    result["dominant_emotion"] = max(
        ("anger", "disgust", "fear", "joy", "sadness"), key=lambda k: result[k]
    )
    return result
