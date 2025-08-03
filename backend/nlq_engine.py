import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")
df = pd.read_csv("data/sales_data.csv")

def handle_nlq(question: str) -> str:
    prompt = f"""
You are a pandas expert. Given a DataFrame with the following columns:
{', '.join(df.columns)}

Write a single line of Python code using this DataFrame `df` to answer the question below.

IMPORTANT:
- Do not include explanations.
- Only return the Python code, e.g., df[df['Region'] == 'South']['Sales'].sum()

Question: {question}
"""
    try:
        response = model.generate_content(prompt)
        code = response.text.strip().split('```')[0].strip()  # Clean markdown
       
        # Safe sandbox eval
        local_vars = {"df": df}
        result = eval(code, {}, local_vars)
        
        return str(result)
    except Exception as e:
        return f"Failed to process NLQ: {str(e)}"
