from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_code(problem: str, feedback: str = "") -> str:
    prompt = f"""
Solve this problem. Return ONLY a Python function.
No explanation, no markdown.

Problem: {problem}

Previous feedback:
{feedback}
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=1024
    )
    return response.choices[0].message.content.strip()
