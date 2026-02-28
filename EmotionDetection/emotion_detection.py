"""
Detección de emociones usando la biblioteca Watson NLP.
Analiza texto y devuelve puntuaciones de emociones y la emoción dominante.
"""
import requests
import json


def emotion_detector(text_to_analyse):
    """
    Analiza el texto con Watson NLP y devuelve las puntuaciones de emoción
    y la emoción dominante en el formato especificado.

    Returns:
        dict con keys: anger, disgust, fear, joy, sadness, dominant_emotion.
        Si la petición falla (HTTP 400 u otro) o el texto está vacío,
        devuelve el mismo formato con valores None.
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # Entrada en blanco o inválida: devolver formato con None (Tarea 7 - HTTP 400)
    if not text_to_analyse or not str(text_to_analyse).strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    payload = {"raw_document": {"text": text_to_analyse}}
    response = requests.post(url, json=payload, headers=headers, timeout=10)

    # Formato de salida correcto (Tarea 3): siempre el mismo dict
    if response.status_code == 200:
        formatted = json.loads(response.text)
        emotions = formatted["emotionPredictions"][0]["emotion"]
        anger = emotions["anger"]
        disgust = emotions["disgust"]
        fear = emotions["fear"]
        joy = emotions["joy"]
        sadness = emotions["sadness"]
        dominant_emotion = max(emotions, key=emotions.get)
        return {
            'anger': anger,
            'disgust': disgust,
            'fear': fear,
            'joy': joy,
            'sadness': sadness,
            'dominant_emotion': dominant_emotion
        }

    # HTTP 400 u otro error: mismo formato con None (Tarea 7)
    return {
        'anger': None,
        'disgust': None,
        'fear': None,
        'joy': None,
        'sadness': None,
        'dominant_emotion': None
    }
