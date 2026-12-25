import streamlit as st
from utils.pdf_extractor import extract_text_from_pdf
from agents.analysis_agent import analyze_blood_report

st.set_page_config(page_title="Health Insights Agent (HIA)", page_icon="🩺", layout="centered")

st.title("🩺 Health Insights Agent (HIA)")
st.write("Upload your blood test report (PDF) to get a simple, jargon-free explanation in your preferred language.")

# Language selector
languages = [
    "English",
    "Telugu (తెలుగు)",
    "Hindi (हिन्दी)",
    "Tamil (தமிழ்)",
    "Kannada (ಕನ್ನಡ)",
    "Malayalam (മലയാളം)",
    "Marathi (मराठी)",
    "Bengali (বাংলা)",
    "Spanish (Español)",
    "French (Français)"
]
selected_language = st.selectbox("🌐 Choose your preferred language:", languages)

uploaded_file = st.file_uploader("📄 Choose a PDF blood report", type=["pdf"])

if uploaded_file is not None:
    if st.button("Analyze Report", type="primary"):
        with st.spinner(f"Reading report and translating insights into {selected_language}..."):
            report_text = extract_text_from_pdf(uploaded_file)
            
            if not report_text:
                st.error("Could not extract text from this PDF. Please upload a text-based PDF (not a scanned image).")
            else:
                analysis = analyze_blood_report(report_text, language=selected_language)
                st.subheader("📋 Your Simple Health Breakdown")
                st.markdown(analysis)
