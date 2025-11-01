import os
import pdfplumber
import nltk
from nltk.corpus import stopwords
import re

# Ensure stopwords are downloaded
nltk.download("stopwords")

# Folder where resumes are stored
RESUME_FOLDER = "resumes"

# Load job description from file
with open("job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read().lower()

# Predefined list of skills (expand this as needed)
SKILLS = {"python", "machine learning", "data science", "nlp", "sql", "deep learning", 
          "django", "flask", "excel", "java", "c++", "cloud computing", "big data", "tensorflow"}

# Function to clean text
def clean_text(text):
    text = re.sub(r"[^\w\s]", "", text.lower())  # Remove special characters
    words = text.split()
    words = [word for word in words if word not in stopwords.words("english")]  # Remove stopwords
    return words

# Extract skills from job description
job_words = clean_text(job_description)
job_skills = {skill for skill in SKILLS if skill in job_words}

print(f"\n🔹 Job requires these skills: {job_skills}")

# Get list of resume files
resume_files = [f for f in os.listdir(RESUME_FOLDER) if f.endswith('.pdf')]

# Store resume match scores
resume_scores = {}

for file in resume_files:
    file_path = os.path.join(RESUME_FOLDER, file)

    with pdfplumber.open(file_path) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())

    cleaned_words = clean_text(text)
    
    # Find skills in resume
    found_skills = {skill for skill in SKILLS if skill in cleaned_words}
    
    # Calculate match percentage
    match_score = len(found_skills & job_skills) / len(job_skills) * 100 if job_skills else 0
    resume_scores[file] = match_score

    print(f"\n📄 Extracted Skills from {file}: {found_skills}")
    print(f"✅ Match Percentage: {match_score:.2f}%")

# Sort resumes by match percentage
sorted_resumes = sorted(resume_scores.items(), key=lambda x: x[1], reverse=True)

print("\n📌 Ranked Resumes (Best Matches First):")
for rank, (resume, score) in enumerate(sorted_resumes, start=1):
    print(f"{rank}. {resume} - {score:.2f}% match")


import pandas as pd

# Save results to a CSV file
df = pd.DataFrame(sorted_resumes, columns=["Resume File", "Match Percentage"])
df.to_csv("resume_ranking.csv", index=False)

print("\n📂 Results saved in 'resume_ranking.csv' ✅")
