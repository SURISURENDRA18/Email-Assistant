import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from app.prompt_versions import PROMPT_V1, PROMPT_V2

load_dotenv()

def get_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not set")

    return AsyncOpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )


async def generate_email_async(intent, facts, tone, version="v1"):
    client = get_client()

    facts_str = "\n".join([f"- {f}" for f in facts])

    prompt_template = PROMPT_V1 if version == "v1" else PROMPT_V2
    prompt = prompt_template.format(intent=intent, facts=facts_str, tone=tone)

    try:
        response = await client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("Groq Error:", str(e))
        return "Error generating email"