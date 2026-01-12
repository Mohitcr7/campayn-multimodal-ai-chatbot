from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_TEXT
from rag.retriever import retrieve_context

client = OpenAI(api_key=OPENAI_API_KEY)

def run_chat(system_prompt, user_message, image_description=None):
    rag_context = retrieve_context(user_message)

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "system",
            "content": f"Relevant platform knowledge:\n{rag_context}"
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    if image_description:
        messages.append({
            "role": "user",
            "content": f"Image context: {image_description}"
        })

    response = client.chat.completions.create(
        model=MODEL_TEXT,
        messages=messages,
        temperature=0.4
    )

    return response.choices[0].message.content