import streamlit as st

st.set_page_config(page_title="AI Resume Analyzer", page_icon="🤖")
st.title("🤖 AI Resume Analyzer")
st.write("Match your Resume with Job Description and get Score!")

resume_text = st.text_area("1. Paste Your Resume Text Here", height=200, placeholder="Ex: I know Python, HTML, CSS, SQL...")
job_text = st.text_area("2. Paste Job Description Here", height=200, placeholder="Ex: We need Python, SQL, Communication...")

if st.button("Analyze Resume"):
    if not resume_text or not job_text:
        st.warning("Please fill both boxes!")
    else:
        def get_skills(text):
            skills = ["python", "java", "html", "css", "javascript", "sql", "react", "node", "git", "github", "communication", "problem solving", "excel", "machine learning", "ai", "data analysis"]
            found = []
            text_low = text.lower()
            for s in skills:
                if s in text_low:
                    found.append(s)
            return set(found)

        resume_skills = get_skills(resume_text)
        job_skills = get_skills(job_text)

        matched = resume_skills & job_skills
        missing = job_skills - resume_skills

        if len(job_skills) > 0:
            score = int(len(matched) / len(job_skills) * 100)
        else:
            score = 0

        st.subheader(f"Match Score: {score}%")
        st.progress(score / 100)

        st.success(f"Matched Skills: {', '.join(matched) if matched else 'None'}")
        st.error(f"Missing Skills: {', '.join(missing) if missing else 'None - Perfect Match!'}")

        st.subheader("Interview Questions:")
        for skill in list(matched)[:5]:
            st.write(f"- What is your experience in {skill.title}?")
        st.write("- Tell me about yourself?")
        st.write("- Why are you fit for this role?")
