import streamlit as st
from groq import Groq
from config.prompts import ANALYSIS_SYSTEM_PROMPT

def analyze_blood_report(report_text: str, language: str = "English") -> str:
    """Sends extracted blood report text to Groq and returns the analysis in the chosen language."""
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
    
    user_message = (
        f"Please explain this blood report in simple, non-medical everyday language. "
        f"Write the entire response in {language}.\n\n"
        f"Blood Report Text:\n{report_text}"
    )
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": ANALYSIS_SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ],
        temperature=0.3,
        max_tokens=3000
    )
    return response.choices[0].message.content
