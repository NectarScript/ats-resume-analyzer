import streamlit as st
import ollama
from utils import extract_text_from_pdf

# Page config
st.set_page_config(page_title="ATS Resume Analyzer", layout="wide")

# Title
st.title("📄 AI ATS Resume Analyzer")

# Sidebar
st.sidebar.title("About")
st.sidebar.info("""
AI-powered ATS Resume Analyzer

Features:
- Resume parsing
- Job matching
- Skill gap analysis
- Improvement suggestions
""")

# Inputs
uploaded_resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

# Button click
if st.button("Analyze Resume"):

    if uploaded_resume is not None and job_description.strip() != "":

        # Extract resume text
        resume_text = extract_text_from_pdf(uploaded_resume)

        # Prompt
        prompt = f"""
You are an advanced ATS (Applicant Tracking System).

Analyze the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Provide:

1. Match Score (percentage)
2. Key Skills Found
3. Missing Skills
4. Suggestions to Improve Resume
"""

        progress = st.progress(0)

        with st.spinner("Analyzing resume..."):
            progress.progress(30)

            response = ollama.chat(
                model="phi",
                messages=[{"role": "user", "content": prompt}]
            )

            progress.progress(100)

        result = response["message"]["content"]

        # Dashboard tabs
        tab1, tab2 = st.tabs(["📊 Dashboard", "📝 Full Report"])

        with tab1:
            st.subheader("Match Score")

            # Demo score (can upgrade later)
            score = 75

            st.metric("Resume Match", f"{score}%")
            st.progress(score / 100)

            st.markdown("### Summary Feedback")
            st.markdown(result)

        with tab2:
            st.subheader("Detailed AI Output")
            st.write(result)

    else:
        st.warning("Please upload a resume and paste a job description.")
