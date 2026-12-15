import io
import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS

st.set_page_config(page_title="Voice Assistant", page_icon="🎤")
st.title("🎤 Talk with Karuppu")
st.caption("Tap the mic, speak, and I'll answer back.")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"].strip())

audio = st.audio_input("Record your question")

if audio:
    with st.spinner("Thinking..."):
            response = client.models.generate_content(
                        model="gemini-2.5-flash",
                                    contents=[
                                                    "Listen to this audio and reply to it in 2 short, simple sentences.",
                                                                    types.Part.from_bytes(data=audio.getvalue(), mime_type="audio/wav"),
                                                                                ],
                                                                                        )
            reply = response.text

    st.write(reply)
    tts = gTTS(reply, lang="en")
    buf = io.BytesIO()
    tts.write_to_fp(buf)
    st.audio(buf.getvalue(), format="audio/mp3", autoplay=True)