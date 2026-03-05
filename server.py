"""
Servidor Flask para la aplicación de detección de emociones con Watson NLP.
Despliegue web de la aplicación (Tarea 6).
Manejo de errores para entrada en blanco (Tarea 7).
Análisis estático (Tarea 8): ejecutar con pylint server.py
o con: python server.py --static-analysis
"""
import os
import subprocess
import sys

from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


def run_static_code_analysis():
    """
    Ejecuta el análisis de código estático con pylint sobre este módulo.
    Demuestra la funcionalidad de análisis estático (Tarea 8).
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run(
        [sys.executable, "-m", "pylint", "server.py"],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
        cwd=script_dir,
    )
    print(result.stdout or result.stderr or "Análisis completado.")
    return result.returncode


@app.route("/")
def render_index_page():
    """Renderiza la página principal de la aplicación."""
    return render_template("index.html")


@app.route("/emotionDetector")
def analyze_emotion():
    """
    Recibe el texto desde la interfaz, ejecuta emotion_detector y devuelve
    el resultado formateado. Responde con 400 si el texto está en blanco
    o si la detección falla (Tarea 7 - manejo de errores).
    """
    text_to_analyse = request.args.get("textToAnalyze", "")

    # Tarea 7 Act 2: manejo de entrada en blanco
    if not text_to_analyse or not text_to_analyse.strip():
        return (
            "Invalid text! Please try again!",
            400
        )

    response = emotion_detector(text_to_analyse)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!", 400

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


if __name__ == "__main__":
    # Tarea 8: ejecución de análisis de código estático (pylint)
    if len(sys.argv) > 1 and sys.argv[1] in ("--static-analysis", "-s"):
        run_static_code_analysis()
    else:
        app.run(host="0.0.0.0", port=5001)
