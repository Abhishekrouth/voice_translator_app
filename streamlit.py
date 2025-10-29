import streamlit as st
import requests

st.title("Voice Translator")

uploaded_file = st.file_uploader("Upload an audio file (MP3 format)", type=["mp3"])

target_language = st.text_input("Enter language")

if uploaded_file and st.button("Translate Audio"):
    files = {
        "audio_file": uploaded_file
        }   
    data = {
        "target_language": target_language
            } 
    response = requests.post("http://127.0.0.1:5000/voice_translator", files=files, data=data)

    if response.status_code == 200:
        result = response.json()
        st.success("Translation Successful!")
        st.write("Original Text:", result["original_text"])
        st.write("Translated Text:", result["translated_text"])
        st.badge("File saved as:", color="green")
        st.write(result["saved_file"])
        audio_file = open("static/output/" + result["saved_file"], "rb")
        audio_bytes = audio_file.read()

        st.audio(audio_bytes, format="audio/mp3")
        
    else:
        st.error(f"Error: {response.status_code}")
        st.json(response.json())