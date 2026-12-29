
import streamlit as st
from google import genai
import io
from gtts import gTTS
st.title("Farman Ai 4.O")




api_key = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)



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
        try:
            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=prompt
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
            )

        except Exception as e:
            st.error(f"Gemini API Error: {e}")

