# Assignment for (30/03/2026)

# Assignment Name: Prompt Engineer

# Question:Write prompts for resume, business idea, and study plan. Compare weak vs strong prompts.

# Description:Learn how prompt quality affects AI output

prompts = {
    "Weak Resume Prompt": "Write resume",
    "Strong Resume Prompt": "Write a professional resume for a fresher Java full stack developer with skills in Java, SQL, and React",

    "Weak Business Prompt": "Give business idea",
    "Strong Business Prompt": "Suggest a profitable AI-based startup idea for students in India with low investment",

    "Weak Study Prompt": "Make study plan",
    "Strong Study Prompt": "Create a 30-day study plan for PGCET preparation with 2 hours daily schedule"
}

for key, value in prompts.items():
    print(f"{key}: {value}\n")