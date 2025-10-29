from flask import Flask, jsonify, request, abort
import requests
import base64
import os
from dotenv import load_dotenv
import timestamp
from datetime import datetime
from gtts import gTTS
import os

app = Flask(__name__)

load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")

@app.errorhandler(400)
def bad_request(e):
    return jsonify({
        "status": "error",
        "code": 400,
        "message": "Bad Request. Audio file is missing."
    }), 400

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "status": "error",
        "code": 404,
        "message": "Not Found. Please provide a target language."
    }), 404

@app.route("/voice_translator", methods=["POST"])
def voice_translation():
    if "audio_file" not in request.files:
        abort(400)

    audio_file = request.files["audio_file"]
    audio_content = base64.b64encode(audio_file.read())
    decoded_audio = audio_content.decode("utf-8")

    url_speech_to_text = f"https://speech.googleapis.com/v1/speech:recognize?key={google_api_key}"
    url_for_translation = f"https://translation.googleapis.com/language/translate/v2?key={google_api_key}"

    body = {
        "config": {
            "encoding": "MP3",
            "sampleRateHertz": 30000,
            "languageCode": "en-US"
        },
        "audio": {
            "content": decoded_audio
        }
    }
    response = requests.post(url_speech_to_text, json=body)
    result = response.json()
 
    if "results" in result:
        transcript = "".join(
            r["alternatives"][0]["transcript"]
            for r in result["results"]
            if r.get("alternatives")
        )
    
    target_language = request.form.get("target_language")
    if not target_language:
        abort(404)

    body_for_translation = {
        "q": transcript,
        "target": target_language,
        "format": "text"
    }

    response_translation = requests.post(url_for_translation, json=body_for_translation)

    result_translation = response_translation.json()
    translated_text = result_translation["data"]["translations"][0]["translatedText"]

    myobj = gTTS(text=translated_text, lang= target_language, slow=False, tld = "co.in")

    timestamp = datetime.now().strftime("%H%M%S")
    output_directory = "static/output"
    filename = timestamp + ".mp3"
    output_path = os.path.join(output_directory, filename)
    
    myobj.save(output_path)

    return jsonify({
        "original_text": transcript,
        "translated_text": translated_text,
        "target_language": target_language,
        "saved_file": filename
              })

if __name__ == "__main__":
    app.run(debug=True)
