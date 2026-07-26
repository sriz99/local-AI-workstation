# Local AI Assistant

A private, local chat assistant built with Streamlit and Ollama. It currently uses the `qwen3:8b` model and keeps chat context during a conversation.

## Features

- Runs the language model locally through Ollama
- Uses `qwen3:8b` for general chat
- Remembers previous messages in the current chat, so follow-up questions have context
- Lets you save important conversations locally
- Lets you reopen, rename, and delete saved conversations from the sidebar
- Does not send chat data to a third-party API

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running
- The Qwen3 model downloaded locally

## Setup

1. Clone or download this project and open its directory.

2. Create and activate a Conda environment:

   ```bash
   conda create -n local-ai-assistant python=3.11
   conda activate local-ai-assistant
   ```

3. Install the Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download the model with Ollama:

   ```bash
   ollama pull qwen3:8b
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

   Streamlit will display a local URL, usually `http://localhost:8501`.

## Using the assistant

1. Type a question at the bottom of the chat and press Enter.
2. Ask a follow-up question normally. The assistant receives the prior messages in the current conversation.
3. To keep a conversation, enter a title under **Save current chat as** in the sidebar and select **Save chat**.
4. Open a saved chat from the **Chat library** in the sidebar. Expand a saved chat to rename or delete it.
5. Select **Clear current chat** to start over without deleting saved conversations.

## Saved-chat storage

Saved conversations are written to:

```text
data/saved_chats.json
```

This folder is ignored by Git because it may contain private information. Back up that file if you want to retain saved chats when moving to another computer.

## Project structure

```text
.
├── app.py                     # Streamlit chat interface
├── config.py                  # Model and system-prompt configuration
├── models/
│   └── ollama_client.py       # Calls the local Ollama API
├── services/
│   ├── chat_service.py        # Chat business logic
│   └── chat_storage.py        # Local saved-chat storage
├── data/                      # Created at runtime; ignored by Git
└── requirements.txt
```

## Configuration

Change the model or assistant instructions in `config.py`:

```python
OLLAMA_MODEL = "qwen3:8b"
```

For example, after downloading another model with Ollama, you can replace it with `qwen3:4b` for lower storage and faster responses.
