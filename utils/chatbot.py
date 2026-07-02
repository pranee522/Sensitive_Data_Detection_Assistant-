import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_question(document, question):

    prompt = f"""
You are an AI Compliance Assistant.

Document:

{document}

User Question:

{question}

Answer the question only based on the document.
If the answer is not present in the document, say:
"The requested information is not available in the document."
"""

    response = model.generate_content(prompt)

    return response.text