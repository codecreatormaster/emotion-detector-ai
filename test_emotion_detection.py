"""
test_emotion_detection.py
----------------------------
Tests emotion_detector() using a mocked Watson NLP response, so the
suite runs without needing live access to IBM Skills Network's lab
environment.

Run with:
    python -m unittest test_emotion_detection.py -v
"""

import unittest
from unittest.mock import MagicMock, patch

from EmotionDetection.emotion_detection import emotion_detector


def _mock_watson_response(anger, disgust, fear, joy, sadness, status_code=200):
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    mock_resp.json.return_value = {
        "emotionPredictions": [
            {
                "emotion": {
                    "anger": anger,
                    "disgust": disgust,
                    "fear": fear,
                    "joy": joy,
                    "sadness": sadness,
                }
            }
        ]
    }
    return mock_resp


class TestEmotionDetector(unittest.TestCase):
    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy_is_dominant(self, mock_post):
        mock_post.return_value = _mock_watson_response(
            anger=0.01, disgust=0.01, fear=0.01, joy=0.9, sadness=0.02
        )
        result = emotion_detector("I am so happy today, this is great news!")
        self.assertEqual(result["dominant_emotion"], "joy")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger_is_dominant(self, mock_post):
        mock_post.return_value = _mock_watson_response(
            anger=0.85, disgust=0.05, fear=0.03, joy=0.01, sadness=0.02
        )
        result = emotion_detector("This makes me absolutely furious!")
        self.assertEqual(result["dominant_emotion"], "anger")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_sadness_is_dominant(self, mock_post):
        mock_post.return_value = _mock_watson_response(
            anger=0.02, disgust=0.01, fear=0.05, joy=0.01, sadness=0.8
        )
        result = emotion_detector("I feel so down and heartbroken today.")
        self.assertEqual(result["dominant_emotion"], "sadness")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank_input_returns_none_values(self, mock_post):
        mock_post.return_value = _mock_watson_response(
            anger=None, disgust=None, fear=None, joy=None, sadness=None,
            status_code=400,
        )
        result = emotion_detector("")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["anger"])

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_result_contains_all_five_emotions(self, mock_post):
        mock_post.return_value = _mock_watson_response(
            anger=0.2, disgust=0.2, fear=0.2, joy=0.2, sadness=0.2
        )
        result = emotion_detector("A neutral-ish statement.")
        for emotion in ("anger", "disgust", "fear", "joy", "sadness"):
            self.assertIn(emotion, result)


if __name__ == "__main__":
    unittest.main()
