from config import OLLAMA_MODEL, SYSTEM_PROMPT
from models.ollama_client import OllamaClient

class Chatservice:

    def __init__(self):
        self.client = OllamaClient()

    def ask(
        self,
        question: str,
        conversation_history: list[dict[str, str]] | None = None,
    ):
        """
        Returns the AI response to a user question.
        """
        response = self.client.generate(
            model=OLLAMA_MODEL,
            system_prompt=SYSTEM_PROMPT,
            user_prompt=question,
            conversation_history=conversation_history,
        )

        return response
