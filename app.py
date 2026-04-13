import streamlit as st
import PyPDF2

# -------------------------------
# Page Setup
# -------------------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get smart suggestions 🚀")

# -------------------------------
# Skill Database
# -------------------------------
skills_db = [
    "python", "java", "c++", "sql", "machine learning",
    "data science", "communication", "teamwork",
    "leadership", "problem solving", "html", "css"
]

# -------------------------------
# Extract Text from PDF
# -------------------------------
def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text.lower()

# -------------------------------
# Analyze Resume
# -------------------------------
def analyze_resume(text):
    found_skills = []
    missing_skills = []

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    return found_skills, missing_skills

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

if uploaded_file is not None:
    text = extract_text(uploaded_file)

    found_skills, missing_skills = analyze_resume(text)

    st.subheader("✅ Skills Found")
    st.write(found_skills)

    st.subheader("❌ Missing Skills")
    st.write(missing_skills)

    # Suggestions
    st.subheader("💡 Suggestions")

    if "project" not in text:
        st.write("👉 Add project details to your resume")

    if "experience" not in text:
        st.write("👉 Include internship or work experience")

    if "education" not in text:
        st.write("👉 Clearly mention your education details")

    if len(found_skills) < 5:
        st.write("👉 Try to add more relevant skills")

    st.success("✅ Resume Analysis Completed")