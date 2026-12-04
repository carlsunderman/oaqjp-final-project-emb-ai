"""Emotion detection using the embedded Watson NLP library."""

import requests


def emotion_detector(text_to_analyze: str) -> str:
    """Send text_to_analyze to the Watson NLP Emotion Predict function.

    Returns the text attribute of the response object received from the
    Emotion Detection function.
    """
    URL = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(URL, json=input_json, headers=HEADERS)

    return response.text
