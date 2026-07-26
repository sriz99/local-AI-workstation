# app.py

import streamlit as st

from services.chat_service import Chatservice
from services.chat_storage import delete_chat, list_saved_chats, rename_chat, save_chat


st.set_page_config(
    page_title="Local AI Assistant",
    page_icon="🤖",
)

st.title("🤖 Local AI Assistant")

#st.write("Ask questions and follow up naturally within this chat.")

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.header("Chat library")
saved_chats = list_saved_chats()

if saved_chats:
    for saved_chat in saved_chats:
        with st.sidebar.expander(saved_chat["title"]):
            if st.button("Open", key=f"open-{saved_chat['id']}", use_container_width=True):
                st.session_state.messages = saved_chat["messages"]
                st.rerun()

            renamed_title = st.text_input(
                "Title",
                value=saved_chat["title"],
                key=f"title-{saved_chat['id']}",
            )
            if st.button("Rename", key=f"rename-{saved_chat['id']}", use_container_width=True):
                title = renamed_title.strip()
                if title:
                    rename_chat(saved_chat["id"], title)
                    st.rerun()
                else:
                    st.warning("A chat title cannot be empty.")

            if st.button("Delete", key=f"delete-{saved_chat['id']}", use_container_width=True):
                delete_chat(saved_chat["id"])
                st.rerun()
else:
    st.sidebar.caption("No saved chats yet.")

st.sidebar.divider()
chat_title = st.sidebar.text_input("Save current chat as", placeholder="e.g. Travel plans")
if st.sidebar.button("Save chat", use_container_width=True):
    if not st.session_state.messages:
        st.sidebar.warning("Start a conversation before saving it.")
    else:
        title = chat_title.strip() or "Untitled chat"
        save_chat(title, st.session_state.messages)
        st.rerun()

if st.sidebar.button("Clear current chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_question = st.chat_input("Message your assistant")

if user_question:
    with st.chat_message("user"):
        st.markdown(user_question)

    chat_service = Chatservice()
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = chat_service.ask(
                user_question,
                conversation_history=st.session_state.messages,
            )
        st.markdown(answer)

    st.session_state.messages.extend(
        [
            {"role": "user", "content": user_question},
            {"role": "assistant", "content": answer},
        ]
    )
