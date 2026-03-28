#Assignment for (02/03/2026)

#Question:Suggest ML problems in college, healthcare, shopping and describe input → output.

#Description:This assignment focuses on identifying real-world machine learning problems and explaining how input data is transformed into useful output using ML models.

#🎓 1. College – Student Performance Prediction

#Input: Study hours, attendance, previous marks
#Output: Predicted final marks or grade

#🏥 2. Healthcare – Disease Prediction

#Input: Symptoms, age, medical history
#Output: Predicted disease or health risk

#🛒 3. Shopping – Product Recommendation System

#Input: User browsing history, purchase history
#Output: Recommended products

#🎓 4. College – Attendance Prediction

#Input: Past attendance records, schedule
#Output: Future attendance prediction

#🏥 5. Healthcare – Patient Readmission Prediction

#Input: Patient records, treatment history
#Output: Probability of hospital readmission

#🛒 6. Shopping – Price Prediction

#Input: Product features, demand, past prices
#Output: Predicted product price

# ML Idea Generator Program

def ml_ideas():
    ideas = [
        {
            "domain": "College",
            "problem": "Student Performance Prediction",
            "input": "Study hours, attendance, previous marks",
            "output": "Predicted marks or grade"
        },
        {
            "domain": "Healthcare",
            "problem": "Disease Prediction",
            "input": "Symptoms, age, medical history",
            "output": "Predicted disease"
        },
        {
            "domain": "Shopping",
            "problem": "Product Recommendation",
            "input": "User browsing and purchase history",
            "output": "Recommended products"
        },
        {
            "domain": "College",
            "problem": "Attendance Prediction",
            "input": "Past attendance data",
            "output": "Future attendance prediction"
        },
        {
            "domain": "Healthcare",
            "problem": "Patient Readmission",
            "input": "Patient records, treatment history",
            "output": "Readmission risk"
        }
    ]

    for i, idea in enumerate(ideas, start=1):
        print(f"\nIdea {i}")
        print("Domain:", idea["domain"])
        print("Problem:", idea["problem"])
        print("Input:", idea["input"])
        print("Output:", idea["output"])

# Run function
ml_ideas()

