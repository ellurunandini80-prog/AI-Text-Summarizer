from google import genai
import streamlit as st

st.set_page_config(
    page_title="AI Summarizer",
    page_icon="✨",
    layout="centered"
)

client = genai.Client(api_key=st.secrets["API_KEY"])
with st.sidebar:
    st.header("⚡ Features")
    st.write("• AI-powered summaries")
    st.write("• Word Counter")
    st.write("• Fast Gemini Response")
    st.write("• Clean UI")

st.title("🚀AI Text Summarizer")
st.caption("Summarize long text instantly using Gemini AI")

text = st.text_area(
    "Enter text",
    height=220,
    placeholder="Paste notes, articles, meeting text, or study material here..."
)
word_count = len(text.split())

st.info(f"📝Word Count: {word_count}")

if st.button("✨ Generate Summary",use_container_width=True):
   if text.strip() == "":
    st.warning("Please enter some text")
   else:
    with st.spinner("Generating summary..."):
      response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"Summarize this in simple points:\n{text}"
)  
    st.divider()

    st.markdown("## 📄 Generated Summary")

    st.markdown(response.text)

    st.balloons()

    st.success("✨ Summary generated successfully!")
    
    st.markdown("---")
    st.caption("Built with Streamlit & Gemini API")