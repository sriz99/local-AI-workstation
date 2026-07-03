from config import OLLAMA_MODEL, SYSTEM_PROMPT
from models.ollama_client import OllamaClient

class Chatservice:

    def __init__(self):
        self.client = OllamaClient()

    def ask(self, question:str):
        """
        Returns the AI response to a user question.
        """
        response = self.client.generate(
            model=OLLAMA_MODEL,
            system_prompt=SYSTEM_PROMPT,
            user_prompt=question
        )

        return response