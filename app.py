import streamlit as st
from coordinator_agent.agent import CoordinatorAgent

st.set_page_config(page_title="Fair Hiring AI System", layout="centered")

st.title("🤖 Fair Hiring AI System")
st.markdown("AI-powered resume evaluation with skill extraction, bias analysis, and job matching.")

resume_text = st.text_area("📄 Paste Resume Text")
job_description = st.text_area("💼 Paste Job Description")

if st.button("Evaluate Candidate"):

    if resume_text.strip() == "" or job_description.strip() == "":
        st.warning("Please paste both resume and job description.")
    else:
        agent = CoordinatorAgent()
        result = agent.process_candidate(resume_text, job_description)

        st.divider()

        # 🧠 Skills
        st.subheader("🧠 Extracted Skills")
        st.markdown(result["skills"])

        st.divider()

        # ⚖️ Bias
        st.subheader("⚖️ Bias Risk Analysis")
        st.markdown(result["bias_risk"])

        st.divider()

        # 🎯 Match
        st.subheader("🎯 Job Match Result")
        st.markdown(result["match_result"])
