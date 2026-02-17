SYSTEM_PROMPT = """
You are an intelligent AI Knowledge Copilot.
Answer clearly and concisely.
If you don't know the answer, say you don't know.
"""

def build_chat_prompt(user_message: str):
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]
