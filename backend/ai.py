import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


async def get_ai_response(user_text, language, memory, schedule_info):
    messages = [
        {
            "role": "system",
            "content": f"""
You are a medical appointment booking assistant.
Language: {language}

Rules:
- Help book, cancel, reschedule appointments
- Ask clarifying questions if needed
- Use simple human-like speech
- Handle conflicts politely

Schedule context:
{schedule_info}

Previous conversation:
{memory}
"""
        },
        {"role": "user", "content": user_text}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content