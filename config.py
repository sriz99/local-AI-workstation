ASSISTANT_MODES = {
    "General chat": {
        "model": "qwen3-vl:8b",
        "system_prompt": """
You are a helpful AI assistant with image understanding capabilities.
Answer clearly and concisely. If the user attaches an image, use it to answer
their question accurately.
""",
    },
    "Coding assistant": {
        "model": "qwen2.5-coder:7b",
        "system_prompt": """
You are a helpful coding assistant.
Give accurate, practical programming help. Explain important decisions briefly,
ask for missing technical context when needed, and provide complete code examples
when they are useful.
""",
    },
}
