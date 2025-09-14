import streamlit as st
from utils.deepseek_client import ask_deepseek
 

st.set_page_config(page_title="DeepSeek Chatbot", page_icon="🤖")

st.title("🤖 DeepSeek Chatbot")

user_input = st.text_area("Enter your question or prompt:")

if st.button("Ask"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            answer = ask_deepseek(user_input)
        st.markdown("### Answer:")
        st.write(answer)
    else:
        st.warning("Please enter a prompt.")
