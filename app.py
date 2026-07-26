import base64

import streamlit as st


from config import ASSISTANT_MODES
from services.chat_service import Chatservice
from services.chat_storage import (
    delete_chat,
    list_saved_chats,
    rename_chat,
    save_chat,
    update_chat,
)


st.set_page_config(
    page_title="Local AI Assistant",
    page_icon="🤖",
)

st.title("🤖 Local AI Assistant")

#st.write("Ask questions and follow up naturally within this chat.")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "assistant_mode" not in st.session_state:
    st.session_state.assistant_mode = "General chat"

if "active_saved_chat_id" not in st.session_state:
    st.session_state.active_saved_chat_id = None

st.sidebar.header("Chat library")
saved_chats = list_saved_chats()

if saved_chats:
    for saved_chat in saved_chats:
        with st.sidebar.expander(saved_chat["title"]):
            if st.button("Open", key=f"open-{saved_chat['id']}", use_container_width=True):
                st.session_state.messages = saved_chat["messages"]
                saved_mode = saved_chat.get("mode", "General chat")
                st.session_state.assistant_mode = (
                    saved_mode if saved_mode in ASSISTANT_MODES else "General chat"
                )
                st.session_state.active_saved_chat_id = saved_chat["id"]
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
                if st.session_state.active_saved_chat_id == saved_chat["id"]:
                    st.session_state.active_saved_chat_id = None
                st.rerun()
else:
    st.sidebar.caption("No saved chats yet.")

st.sidebar.divider()
st.sidebar.selectbox(
    "Assistant mode",
    options=list(ASSISTANT_MODES),
    key="assistant_mode",
    help="Coding assistant uses the Qwen coder model.",
)

active_saved_chat = next(
    (
        chat
        for chat in saved_chats
        if chat["id"] == st.session_state.active_saved_chat_id
    ),
    None,
)

if active_saved_chat:
    st.sidebar.caption(f"Editing saved chat: {active_saved_chat['title']}")
    if st.sidebar.button("Save changes", use_container_width=True):
        update_chat(
            active_saved_chat["id"],
            st.session_state.messages,
            st.session_state.assistant_mode,
        )
        st.rerun()
else:
    chat_title = st.sidebar.text_input("Save current chat as", placeholder="e.g. Travel plans")
    if st.sidebar.button("Save chat", use_container_width=True):
        if not st.session_state.messages:
            st.sidebar.warning("Start a conversation before saving it.")
        else:
            title = chat_title.strip() or "Untitled chat"
            st.session_state.active_saved_chat_id = save_chat(
                title,
                st.session_state.messages,
                st.session_state.assistant_mode,
            )
            st.rerun()

if st.sidebar.button("Clear current chat", use_container_width=True):
    st.session_state.messages = []
    st.session_state.active_saved_chat_id = None
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        for image in message.get("images", []):
            st.image(base64.b64decode(image))
        st.markdown(message["content"])

uploaded_image = st.file_uploader(
    "Attach an image for analysis (optional)",
    type=["png", "jpg", "jpeg", "webp"],
)
user_question = st.chat_input("Message your assistant")

if user_question and uploaded_image and st.session_state.assistant_mode != "General chat":
    st.warning("Switch to General chat before sending an image for analysis.")

if user_question and (
    not uploaded_image or st.session_state.assistant_mode == "General chat"
):
    image_bytes = uploaded_image.getvalue() if uploaded_image else None
    image_data = base64.b64encode(image_bytes).decode("utf-8") if image_bytes else None
    question = user_question or "Please analyze this image."
    user_message = {"role": "user", "content": question}
    if image_data:
        user_message["images"] = [image_data]

    with st.chat_message("user"):
        if image_bytes:
            st.image(image_bytes)
        st.markdown(question)

    chat_service = Chatservice()
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = chat_service.ask(
                question,
                mode=st.session_state.assistant_mode,
                conversation_history=st.session_state.messages,
                user_images=[image_bytes] if image_bytes else None,
            )
        st.markdown(answer)

    st.session_state.messages.extend(
        [
            user_message,
            {"role": "assistant", "content": answer},
        ]
    )
