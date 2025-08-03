import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("❌ Gemini API key not found in .env file")

genai.configure(api_key=api_key)
model = genai.GenerativeModel(model_name="gemini-1.5-flash") 



def classify_query_with_adk(question: str) -> str:
    prompt = f"""
You are a router agent. Classify the following question into one of two categories:

1. "nlq" - if it is a structured question (suitable for querying CSVs or spreadsheets)
2. "rag" - if it is an unstructured, semantic, or general knowledge question (for PDFs)

Only return either "nlq" or "rag".

Question: "{question}"
Answer:
"""
    result = model.generate_content(prompt)
    classification = result.text.strip().lower()
    return classification if classification in ["nlq", "rag"] else "rag"
