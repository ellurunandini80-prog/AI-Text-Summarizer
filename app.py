from google import genai
import streamlit as st

client = genai.Client(api_key="AIzaSyAJhWP2uO_KiDd2jHr9ScIHztHSRD4lUbQ")

st.title("🤖 AI Text Summarizer")

text = st.text_area("Enter text")

if st.button("Summarize"):

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=f"Summarize this in simple points:\n{text}"
    )

    st.write(response.text)