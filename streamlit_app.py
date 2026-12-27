from google import genai

st.title('جیمینائی چیٹ بوٹ')

# اے پی آئی کی سیٹنگ سائیڈ بار میں
api_key = st.sidebar.text_input('API Key ڈالیں', type='password')

if api_key:
    client = genai.Client(api_key=api_key)
else:
    # ڈیفالٹ انوائرمنٹ ویری ایبل استعمال کریں
    client = genai.Client()

# چیٹ ہسٹری کو محفوظ رکھنا
if 'messages' not in st.session_state:
    st.session_state.messages = []

# پرانی چیٹس ڈسپلے کریں
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# نیا سوال پوچھنا
if prompt := st.chat_input('کچھ پوچھیں...'):
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    with st.chat_message('user'):
        st.markdown(prompt)

    with st.chat_message('assistant'):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        st.markdown(response.text)
        st.session_state.messages.append({'role': 'assistant', 'content': response.text})
