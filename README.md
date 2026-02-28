# Emotion Detection - Watson NLP

**Nombre del proyecto:** Emotion Detection con Watson NLP y Flask  

Aplicación de detección de emociones utilizando la biblioteca Watson NLP. Analiza texto en inglés y devuelve las puntuaciones de emociones (anger, disgust, fear, joy, sadness) y la emoción dominante.

## Estructura del proyecto

- `EmotionDetection/` – Paquete con el módulo de detección de emociones
- `server.py` – Aplicación Flask (despliegue web)
- `test_emotion_detection.py` – Pruebas unitarias
- `templates/index.html` – Interfaz web

## Requisitos

- Python 3.8+
- Flask, requests

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

1. Ejecutar el servidor:

```bash
python server.py
```

2. Abrir en el navegador: http://localhost:5000

3. Introducir texto y pulsar "Run Emotion Detection".

## Pruebas unitarias

```bash
python test_emotion_detection.py
```

## Análisis estático (Tarea 8)

Ejecutar análisis estático con pylint sobre el servidor:

```bash
pylint server.py
```

Se requiere una puntuación adecuada (sin errores críticos).

## Autor

Proyecto realizado como parte del curso de desarrollo con Watson NLP y Flask.
