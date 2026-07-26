import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


CHAT_HISTORY_FILE = Path(__file__).resolve().parents[1] / "data" / "saved_chats.json"


def list_saved_chats() -> list[dict]:
    """Return saved chats, most recently updated first."""
    if not CHAT_HISTORY_FILE.exists():
        return []

    try:
        chats = json.loads(CHAT_HISTORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

    return sorted(
        chats,
        key=lambda chat: chat.get("updated_at", chat["saved_at"]),
        reverse=True,
    )


def save_chat(title: str, messages: list[dict[str, str]], mode: str) -> str:
    """Persist a copy of a conversation locally."""
    chats = list_saved_chats()
    chat_id = str(uuid4())
    timestamp = datetime.now(timezone.utc).isoformat()
    chats.append(
        {
            "id": chat_id,
            "title": title,
            "saved_at": timestamp,
            "updated_at": timestamp,
            "mode": mode,
            "messages": messages,
        }
    )

    _write_chats(chats)
    return chat_id


def update_chat(chat_id: str, messages: list[dict[str, str]], mode: str) -> bool:
    """Update an existing saved conversation without changing its title."""
    chats = list_saved_chats()
    for chat in chats:
        if chat["id"] == chat_id:
            chat["messages"] = messages
            chat["mode"] = mode
            chat["updated_at"] = datetime.now(timezone.utc).isoformat()
            _write_chats(chats)
            return True

    return False


def rename_chat(chat_id: str, title: str) -> None:
    """Change the display title of a saved conversation."""
    chats = list_saved_chats()
    for chat in chats:
        if chat["id"] == chat_id:
            chat["title"] = title
            chat["updated_at"] = datetime.now(timezone.utc).isoformat()
            _write_chats(chats)
            return


def delete_chat(chat_id: str) -> None:
    """Permanently remove one saved conversation."""
    chats = list_saved_chats()
    updated_chats = [chat for chat in chats if chat["id"] != chat_id]
    if len(updated_chats) != len(chats):
        _write_chats(updated_chats)


def _write_chats(chats: list[dict]) -> None:
    """Write chat storage atomically to avoid a partial save on interruption."""
    CHAT_HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = CHAT_HISTORY_FILE.with_suffix(".tmp")
    temporary_file.write_text(json.dumps(chats, indent=2), encoding="utf-8")
    temporary_file.replace(CHAT_HISTORY_FILE)
