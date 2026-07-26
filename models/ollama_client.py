import base64
from typing import Sequence

from ollama import chat

class OllamaClient:

    def generate(
        self,
        model: str,
        system_prompt: str,
        user_prompt: str,
        conversation_history: Sequence[dict[str, str]] | None = None,
        user_images: Sequence[bytes] | None = None,
    ):
        """
        Sends a prompt to Ollama and returns the generated response.
        """

        messages = [{"role": "system", "content": system_prompt}]
        for message in conversation_history or []:
            prepared_message = {
                "role": message["role"],
                "content": message["content"],
            }
            if message.get("images"):
                prepared_message["images"] = [
                    base64.b64decode(image) for image in message["images"]
                ]
            messages.append(prepared_message)

        user_message = {"role": "user", "content": user_prompt}
        if user_images:
            user_message["images"] = list(user_images)
        messages.append(user_message)

        response = chat(model=model, messages=messages)

        message = response.get('message', {})
        content = message.get('content', '')

        return content
