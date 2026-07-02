import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_summary(text):

    prompt = f"""
You are a Cyber Security and Compliance Expert.

Analyze the following document and generate:

1. Summary
2. Compliance Observations
3. Security Risks
4. Suggested Remediation

Document:

{text}
"""

    response = model.generate_content(prompt)

    return response.text