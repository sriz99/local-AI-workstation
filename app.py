# app.py

import streamlit as st

from services.chat_service import Chatservice


st.set_page_config(
    page_title="Local AI Assistant",
    page_icon="🤖",
)

st.title("🤖 Local AI Assistant")

st.write("Ask anything!")

chat_service = Chatservice()

user_question = st.text_area(
    "Your Question",
    height=150,
)

if st.button("Generate Response"):

    if user_question.strip():

        with st.spinner("Thinking..."):

            answer = chat_service.ask(user_question)

        st.markdown("### Response")

        st.write(answer)

    else:
        st.warning("Please enter a question.")