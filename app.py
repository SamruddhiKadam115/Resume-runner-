import streamlit as st
import pandas as pd

# Load resume ranking results
st.title("📄 AI-Powered Resume Screener")
st.write("This app ranks resumes based on match percentage.")

# Read CSV
df = pd.read_csv("resume_ranking.csv")

# Display ranked resumes
st.dataframe(df)

# Highlight best match
st.success(f"✅ Best Match: {df.iloc[0]['Resume File']} with {df.iloc[0]['Match Percentage']}% match")
