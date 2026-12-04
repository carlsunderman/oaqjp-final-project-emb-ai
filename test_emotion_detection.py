"""Unit tests for the EmotionDetection package."""

import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Verify the dominant emotion returned for each statement."""

    def test_joy(self):
        text_to_analyze = "I am glad this happened"
        response = emotion_detector(text_to_analyze)
        self.assertEqual(response["dominant_emotion"], "joy")

    def test_anger(self):
        text_to_analyze = "I am really mad about this"
        response = emotion_detector(text_to_analyze)
        self.assertEqual(response["dominant_emotion"], "anger")

    def test_disgust(self):
        text_to_analyze = "I feel disgusted just hearing about this"
        response = emotion_detector(text_to_analyze)
        self.assertEqual(response["dominant_emotion"], "disgust")

    def test_sadness(self):
        text_to_analyze = "I am so sad about this"
        response = emotion_detector(text_to_analyze)
        self.assertEqual(response["dominant_emotion"], "sadness")

    def test_fear(self):
        text_to_analyze = "I am really afraid that this will happen"
        response = emotion_detector(text_to_analyze)
        self.assertEqual(response["dominant_emotion"], "fear")


if __name__ == "__main__":
    unittest.main()
