# Voice Translator App

This is a voice translator built using Flask, Google cloud API, gtts and Streamlit. It accepts an audio file from user 
and a target language. First it converts the audio in text format in en-US using Speech-to-text, it translates the entire transcript into targeted language, and then generate a audio file of the translated text in targeted langauge.

## Features:

* @app.route("/voice_translator", methods=["POST"]):Takes audio and target language (form) as input and 
  use url_speech_to_text and url_for_translation to convert audio to text and translate the text respectively.

* config:
1. encoding: To accept mp3 files
2. sampleRateHertz: sampling rate of audio, here it's 30000
3. languageCode: To convert the speech in English (en-US)
4. Error Handlers: @app.errorhandler(400) and @app.errorhandler(404)
5. load_dotenv(): To load google api key from .env file
6. base64: To convert audio from a binary file into text format

* gtts(Google Text-to-Speech): Converts the translated text into audio file in the targeted language,
and save the file in static/output folder with timestamps(%H%M%S) as filenames. I've kept the speed 
of the voice fast and tld as co.in

* Streamlit: It display the Original text, Translated text and saved file name (timestamp)
  and an audio player (st.audio) which plays the generated audio in targeted language.

## Technologies uses:

1. Flask
2. Google cloud APIs
3. gtts
4. Streamlit

### Voice Translation

![alt text](images/endpoint.png)

### Streamlit output

![alt text](images/Streamlit_output.png)

### Errors:
 
When target language is missing 
![alt text](images/target_language_missing.png)

When audio is missing
![alt text](images/Audio_missing.png)

