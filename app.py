import io
import requests
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

langs = {"English": "en", "Hindi": "hi", "Bengali": "bn",
         "Tamil": "ta", "Telugu": "te", "Marathi": "mr",
         "French": "fr", "Spanish": "es", "German": "de",
         "Japanese": "ja"}

def translate(text, src, tgt):
    try:
        return GoogleTranslator(source=src, target=tgt).translate(text)
    except Exception:
        data = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": f"{src}|{tgt}"},
            timeout=15).json()
        if str(data["responseStatus"]) != "200":
            raise Exception(data["responseDetails"])
        for m in data.get("matches", []):
            if m.get("created-by") == "MT!":
                return m["translation"]
        return data["responseData"]["translatedText"]

st.title("Language Translation Tool")
text = st.text_area("Enter text")
source = st.selectbox("From", list(langs))
target = st.selectbox("To", list(langs), index=1)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    elif source == target:
        st.warning("Choose two different languages.")
    elif len(text.encode("utf-8")) > 500:
        st.warning("Please enter a shorter text.")
    else:
        try:
            result = translate(text, langs[source], langs[target])
            st.code(result, language=None, wrap_lines=True)
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()
        try:
            audio = io.BytesIO()
            gTTS(result, lang=langs[target]).write_to_fp(audio)
            st.audio(audio.getvalue(), format="audio/mp3")
        except Exception:
            st.info("Audio is not available right now.")
