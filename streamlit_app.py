
import streamlit as st
from google import genai
from gtts import gTTS

ST.TITLE("جیمینائی چیٹ بوٹ")

# API کی سیٹنگ
api_key = st.sidebar.text_input( "API Key ڈالیں", type="password")

if api_key:
    client = genai.Client(api_key=api_key)
else:
    try:
        client = genai.Client()
    except Exception:
        st.error(
            "براہ کرم سائیڈ بار میں درست API Key درج کریں۔"
        )
        st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input( "کچھ پوچھیں..."):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        response_text = response.text
        st.markdown(response_text)

        tts = gTTS(text=response_text, lang="ur")
        audio_io = io.BytesIO()
        tts.write_to_fp(audio_io)
        audio_io.seek(0)

        st.audio(audio_io, format="audio/mp3")

        st.session_state.messages.append(
            {"role": "assistant", "content": response_text}
