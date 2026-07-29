import streamlit as st
from groq import Groq

client = Groq(api_key="YOUR_GROQ_API_KEY")

st.title("AI Resume Role Checker")

role = st.text_input("Target Role")

summary = st.text_area("Paste Resume Summary")

if st.button("Analyze"):

    prompt = f"""
    You are an ATS Resume Reviewer.

    Target Role:
    {role}

    Resume Summary:
    {summary}

    Give:
    1. Match Score
    2. Suitable or Not
    3. Strengths
    4. Missing Skills
    5. Suggestions
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    st.markdown(response.choices[0].message.content)
