from dotenv import load_dotenv
import requests
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

def ask_llm(question, context):

    prompt = f"""
You are a document question answering assistant.

Use ONLY the provided context.

If the answer is not present in the context, reply exactly:

"I could not find this information in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(

        "https://api.mistral.ai/v1/chat/completions",

        headers={

            "Authorization": f"Bearer {API_KEY}",

            "Content-Type": "application/json"

        },

        json={

            "model": "mistral-small-latest",

            "messages": [

                {
                    "role": "user",
                    "content": prompt
                }

            ]

        }

    )

    return response.json()["choices"][0]["message"]["content"]