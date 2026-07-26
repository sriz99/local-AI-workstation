from config import ASSISTANT_MODES
from models.ollama_client import OllamaClient

class Chatservice:

    def __init__(self):
        self.client = OllamaClient()

    def ask(
        self,
        question: str,
        mode: str = "General chat",
        conversation_history: list[dict[str, str]] | None = None,
        user_images: list[bytes] | None = None,
    ):
        """
        Returns the AI response to a user question.
        """
        if mode not in ASSISTANT_MODES:
            raise ValueError(f"Unknown assistant mode: {mode}")

        assistant_config = ASSISTANT_MODES[mode]
        response = self.client.generate(
            model=assistant_config["model"],
            system_prompt=assistant_config["system_prompt"],
            user_prompt=question,
            conversation_history=conversation_history,
            user_images=user_images,
        )

        return response
