import streamlit as st
import re
import langchain_helper

st.title("🚀 Smart Hiring Assistant")
st.markdown(
    "💡 **Quickly analyze candidate profiles, uncover top skills, and get ideal role suggestions**"
)

# Text input for candidate info
candidate_info = st.text_area(
    "📝 Paste candidate resume or profile here:",
    height=200
)



if candidate_info:
    response = langchain_helper.analyze_candidate(candidate_info)

    # Clean and display summary
    summary = response['summary'].strip()
    st.subheader("Candidate Summary")
    st.write(summary)

    # Clean and display skills
    skills_raw = response['skills'].strip()
    skills_list = [skill.strip() for skill in re.split(r'[,\n]', skills_raw) if skill.strip()]
    st.subheader("Key Skills")
    for skill in skills_list:
        st.markdown(f"- {skill}")

    # Clean and display recommended roles
    roles_raw = response['roles'].strip()
    roles_list = [role.strip() for role in re.split(r'[,\n]', roles_raw) if role.strip()]
    st.subheader("Recommended Roles")
    for role in roles_list:
        st.markdown(f"- {role}")



