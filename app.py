import io
import requests
import streamlit as st
from gtts import gTTS

langs = {"English": "en", "Hindi": "hi", "Bengali": "bn",
         "Tamil": "ta", "Telugu": "te", "Marathi": "mr",
         "French": "fr", "Spanish": "es", "German": "de",
         "Japanese": "ja"}

def translate(text, src, tgt):
    r = requests.get(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": src, "tl": tgt,
                "dt": "t", "q": text},
        timeout=15)
    r.raise_for_status()
    return "".join(part[0] for part in r.json()[0])

st.title("Language Translation Tool")
st.caption("Version 3")
text = st.text_area("Enter text", max_chars=500)
source = st.selectbox("From", list(langs))
target = st.selectbox("To", list(langs), index=1)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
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
