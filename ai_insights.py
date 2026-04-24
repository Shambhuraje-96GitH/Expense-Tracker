import streamlit as st
from groq import Groq


def generate_insights(df):
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return (
            "Missing GROQ_API_KEY in Streamlit secrets. "
            "Add it to .streamlit/secrets.toml before generating insights."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
    Analyze the following expense data:

    {df.to_string(index=False)}

    Provide:
    - Spending patterns
    - Cost-cutting suggestions
    - Any unusual or high-spend categories
    """

    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content
