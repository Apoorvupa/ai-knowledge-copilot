import os
from openai import OpenAI

from app.ai.llm.settings import llm_settings
from app.ai.llm.prompts import build_chat_prompt
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_response(user_message: str) -> str:
    messages = build_chat_prompt(user_message)

    response = client.chat.completions.create(
        model=llm_settings.MODEL_NAME,
        messages=messages,
        temperature=llm_settings.TEMPERATURE,
        max_tokens=llm_settings.MAX_TOKENS,
    )

    return response.choices[0].message.content
