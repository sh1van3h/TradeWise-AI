from groq import Groq

from app.core.config import settings


client = Groq(
    api_key=settings.GROQ_API_KEY
)


def generate_with_groq(prompt: str):

    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "system",
                "content": "You are a financial portfolio assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.7
    )


    return response.choices[0].message.content