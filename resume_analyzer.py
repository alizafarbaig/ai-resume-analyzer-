# AI Resume Analyzer

skills_database = [
    "python",
    "machine learning",
    "deep learning",
    "sql",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "git",
    "data analysis"
]

with open("sample_resume.txt", "r", encoding="utf-8") as file:
    resume = file.read().lower()

found_skills = []

for skill in skills_database:
    if skill in resume:
        found_skills.append(skill)

score = len(found_skills) * 10

print("\n===== AI Resume Analysis =====")
print(f"Resume Score: {score}/100")

print("\nDetected Skills:")
for skill in found_skills:
    print("-", skill)

missing_skills = list(set(skills_database) - set(found_skills))

print("\nRecommended Skills:")
for skill in missing_skills:
    print("-", skill)
