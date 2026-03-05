"""
Pruebas unitarias para emotion_detector (Tarea 5).
Comprueban que cada emoción dominante se detecta correctamente
y que la entrada vacía se maneja (dominant_emotion None).
"""
import json
import unittest
from unittest.mock import patch

from EmotionDetection.emotion_detection import emotion_detector


def _fake_response(dominant_emotion):
    """Respuesta falsa de la API con una emoción dominante."""
    emotions = {"anger": 0.1, "disgust": 0.1, "fear": 0.1, "joy": 0.1, "sadness": 0.1}
    emotions[dominant_emotion] = 0.9
    return json.dumps({
        "emotionPredictions": [{"emotion": emotions}]
    })


class TestEmotionDetector(unittest.TestCase):
    """Casos de prueba para la función emotion_detector."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy(self, mock_post):
        """Emoción dominante: joy."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.text = _fake_response("joy")
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger(self, mock_post):
        """Emoción dominante: anger."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.text = _fake_response("anger")
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result["dominant_emotion"], "anger")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_disgust(self, mock_post):
        """Emoción dominante: disgust."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.text = _fake_response("disgust")
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result["dominant_emotion"], "disgust")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_sadness(self, mock_post):
        """Emoción dominante: sadness."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.text = _fake_response("sadness")
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result["dominant_emotion"], "sadness")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_fear(self, mock_post):
        """Emoción dominante: fear."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.text = _fake_response("fear")
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result["dominant_emotion"], "fear")

    def test_empty_input(self):
        """Entrada vacía: dominant_emotion debe ser None."""
        result = emotion_detector("")
        self.assertIsNone(result["dominant_emotion"])


if __name__ == "__main__":
    unittest.main()
