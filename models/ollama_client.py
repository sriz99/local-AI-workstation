from ollama import chat

class OllamaClient:

    def generate(self, 
                 model: str,
                 system_prompt: str,
                 user_prompt: str):
        
        """
        Sends a prompt to Ollama and returns the generated response.
        """

        response = chat(
            model=model,
            messages = [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        message = response.get('message', {})
        content = message.get('content', '')

        return content