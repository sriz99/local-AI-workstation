import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


CHAT_HISTORY_FILE = Path(__file__).resolve().parents[1] / "data" / "saved_chats.json"


def list_saved_chats() -> list[dict]:
    """Return saved chats, newest first."""
    if not CHAT_HISTORY_FILE.exists():
        return []

    try:
        chats = json.loads(CHAT_HISTORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

    return sorted(chats, key=lambda chat: chat["saved_at"], reverse=True)


def save_chat(title: str, messages: list[dict[str, str]]) -> None:
    """Persist a copy of a conversation locally."""
    chats = list_saved_chats()
    chats.append(
        {
            "id": str(uuid4()),
            "title": title,
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "messages": messages,
        }
    )

    _write_chats(chats)


def rename_chat(chat_id: str, title: str) -> None:
    """Change the display title of a saved conversation."""
    chats = list_saved_chats()
    for chat in chats:
        if chat["id"] == chat_id:
            chat["title"] = title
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
