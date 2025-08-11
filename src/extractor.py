from io import BytesIO
from pdfminer.high_level import extract_text
import tempfile

def extract_text_from_pdf_or_text(uploaded_file) -> str:
    """
    Accepts a Streamlit-uploaded file (pdf or txt) and returns extracted plain text.
    """
    filetype = uploaded_file.type if hasattr(uploaded_file, "type") else ""
    name = uploaded_file.name if hasattr(uploaded_file, "name") else "upload"
    # PDF
    if name.lower().endswith(".pdf") or filetype == "application/pdf":
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.getbuffer())
            tmp.flush()
            text = extract_text(tmp.name)
        return text
    # TXT or fallback
    try:
        raw = uploaded_file.getvalue()
        if isinstance(raw, bytes):
            return raw.decode(errors="ignore")
        return str(raw)
    except Exception:
        return ""
