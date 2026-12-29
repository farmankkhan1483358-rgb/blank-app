import streamlit as st
import requests
import io
from gtts import gTTS

st.set_page_config(
    page_title="Farman AI 4.0",
    page_icon="🤖"
)

st.title("Farman AI 4.0")

# Get API Key from Streamlit Secrets
if "GEMINI_API_KEY" not in st.secrets:
    st.error("GEMINI_API_KEY is missing in Streamlit Secrets.")
    st.stop()

api_key = st.secrets["GEMINI_API_KEY"].strip()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("کچھ پوچھیں...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Farman AI سوچ رہا ہے..."):

            try:
                # Prepare conversation history
                contents = []

                for msg in st.session_state.messages:
                    contents.append({
                        "role": (
                            "user" if msg["role"] == "user"
                            else "model"
                        ),
                        "parts": [
                            {"text": msg["content"]}
                        ]
                    })

                # Gemini REST API
                url = (
                    "https://generativelanguage.googleapis.com/"
                    "v1beta/models/gemini-3.8-flash:generateContent"
                )

                headers = {
                    "Content-Type": "application/json",
                    "x-goog-api-key": api_key
                }

                payload = {
                    "contents": contents
                }

                response = requests.post(
                    url,
                    headers=headers,
                    json=payload,
                    timeout=60
                )

                if response.status_code != 200:
                    st.error(
                        f"Gemini API Error {response.status_code}: "
                        f"{response.text[:1500]}"
                    )

                else:
                    data = response.json()

                    response_text = "".join(
                        part.get("text", "")
                        for part in data["candidates"][0]
                        ["content"]["parts"]
                    )

                    st.markdown(response_text)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response_text
                    })

                    # Urdu voice output
                    try:
                        tts = gTTS(
                            text=response_text,
                            lang="ur"
                        )

                        audio_io = io.BytesIO()
                        tts.write_to_fp(audio_io)
                        audio_io.seek(0)

                        st.audio(
                            audio_io.getvalue(),
                            format="audio/mp3"
                        )

                    except Exception as voice_error:
                        st.warning(
                            f"Voice error: {voice_error}"
                        )

            except requests.exceptions.RequestException as e:
                st.error(f"Connection Error: {e}")

            except Exception as e:
                st.error(f"Application Error: {e}")
