import io
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

langs = {"English": "en", "Hindi": "hi", "Bengali": "bn",
         "Tamil": "ta", "Telugu": "te", "Marathi": "mr",
         "French": "fr", "Spanish": "es", "German": "de",
         "Japanese": "ja"}

st.title("Language Translation Tool")
text = st.text_area("Enter text")
source = st.selectbox("From", list(langs))
target = st.selectbox("To", list(langs), index=1)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            result = GoogleTranslator(
                source=langs[source],
                target=langs[target]).translate(text)
            st.code(result, language=None, wrap_lines=True)
            audio = io.BytesIO()
            gTTS(result, lang=langs[target]).write_to_fp(audio)
            st.audio(audio.getvalue(), format="audio/mp3")
        except Exception as e:
            st.error(f"Error: {e}")
