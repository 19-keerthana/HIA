import pdfplumber

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts all text from an uploaded PDF file."""
    extracted_text = []
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                extracted_text.append(text)
    return "\n".join(extracted_text).strip()
