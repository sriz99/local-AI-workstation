from typing import Sequence

from ollama import chat

class OllamaClient:

    def generate(
        self,
        model: str,
        system_prompt: str,
        user_prompt: str,
        conversation_history: Sequence[dict[str, str]] | None = None,
    ):
        """
        Sends a prompt to Ollama and returns the generated response.
        """

        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(conversation_history or [])
        messages.append({"role": "user", "content": user_prompt})

        response = chat(model=model, messages=messages)

        message = response.get('message', {})
        content = message.get('content', '')

        return content
