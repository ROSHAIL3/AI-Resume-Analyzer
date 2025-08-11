import streamlit as st
import pandas as pd

from src.auth import check_credentials
from src.extractor import extract_text_from_pdf_or_text
from src.nlp_utils import extract_keywords_spacy, get_readability_score
from src.matchers import score_resume_vs_jd, top_missing_skills
from src.visuals import show_header, show_keyword_chart, show_score_gauge

# --- Page config ---
st.set_page_config(page_title="AI Resume Analyzer", layout="wide", page_icon="🧾")
show_header()

# --- Login ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.sidebar.title("Login")
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")
    if st.sidebar.button("Sign in"):
        ok = check_credentials(username, password)
        if ok:
            st.session_state.logged_in = True
            st.experimental_rerun()
        else:
            st.sidebar.error("Invalid credentials.")
    st.stop()

# --- Main UI ---
st.sidebar.success("Logged in")
st.sidebar.markdown("**Upload** your resume (PDF or .txt) and paste a Job Description to compare.")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("1) Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF or TXT resume", type=["pdf", "txt"])
    resume_text = ""
    if uploaded_file is not None:
        resume_text = extract_text_from_pdf_or_text(uploaded_file)
        st.text_area("Parsed resume text", resume_text[:10000], height=220)

    st.subheader("2) Job Description (paste)")
    jd_text = st.text_area("Paste job description here", height=220)

    if st.button("Analyze"):
        if not resume_text:
            st.error("Please upload a resume.")
        elif not jd_text.strip():
            st.error("Please paste a job description.")
        else:
            with st.spinner("Analyzing..."):
                resume_kws = extract_keywords_spacy(resume_text, top_n=30)
                jd_kws = extract_keywords_spacy(jd_text, top_n=30)
                readability = get_readability_score(resume_text)
                score, detail = score_resume_vs_jd(resume_text, jd_text)
                missing = top_missing_skills(jd_kws, resume_kws)

            st.success("Analysis complete")

            st.header("Results")
            st.metric("Match Score", f"{score * 100:.1f}%")
            show_score_gauge(score)

            st.subheader("Resume Highlights / Readability")
            st.write(f"Estimated readability score (Flesch): {readability:.1f}")

            st.subheader("Top keywords in your resume")
            show_keyword_chart(resume_kws, title="Resume keywords")

            st.subheader("Top keywords in Job Description")
            show_keyword_chart(jd_kws, title="JD keywords")

            st.subheader("Missing / Highly recommended skills")
            if missing:
                st.write(", ".join(missing))
            else:
                st.write("No obvious missing keywords found.")

            st.subheader("Detailed similarity info")
            st.dataframe(pd.DataFrame(detail).T)

            st.subheader("Quick suggestions")
            st.markdown("""
                - Add specific keywords from the job description that are relevant (see *Missing skills*).
                - Use measurable achievements (numbers, percentages).
                - Use active verbs (implemented, designed, reduced, improved).
                - Ensure skills are visible near top (summary / skills section).
            """)

with col2:
    st.subheader("Quick actions")
    if st.button("Download suggested resume template"):
        st.info("Template download not yet implemented in demo.")
    st.markdown("---")
    st.subheader("Example settings")
    st.write("- Top keywords extraction: spaCy noun chunks + entities")
    st.write("- Scoring: TF-IDF + cosine similarity")

st.markdown("---")
st.caption("Built with spaCy + scikit-learn + Streamlit")
