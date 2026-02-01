import streamlit as st
from groq_sentiment import analyze_sentiment_with_groq

st.set_page_config(page_title="Sentiment Chatbot", page_icon="🤖")

st.title("🤖 Sentiment-Aware Customer Support Chatbot")
st.write("Detects sentiment and responds empathetically.")

user_input = st.text_area("Enter your message")

if st.button("Analyze"):
    if user_input.strip():
        with st.spinner("Analyzing..."):
            response = analyze_sentiment_with_groq(user_input)
        st.subheader("Chatbot Response")
        st.text(response)
    else:
        st.warning("Please enter a message.")
