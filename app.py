import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="AI StudyPal Virtual Lab", layout="wide")

# ---------------- SIDEBAR ----------------
menu = st.sidebar.selectbox("Navigation", [
    "Home",
    "Theory",
    "Principle",
    "AI Study Planner",
    "Weakness Analyzer",
    "Smart Suggestions",
    "Quiz",
    "Feedback"
])

# ---------------- HOME ----------------
if menu == "Home":
    st.title("🧠 AI StudyPal – Intelligent Study Planning Virtual Lab")
    
    st.subheader("🎯 Objective")
    st.write("""
    To develop an AI-powered academic planning system 
    that analyzes student performance and generates adaptive study schedules.
    """)

    st.subheader("🚀 Innovation Highlights")
    st.write("✔ AI-Based Priority Score Calculation")
    st.write("✔ Smart Time Allocation Algorithm")
    st.write("✔ Weak Subject Detection")
    st.write("✔ Adaptive Study Suggestions")
    st.write("✔ Performance Quiz Feedback System")

    st.info("This Virtual Lab simulates an AI academic assistant.")

# ---------------- THEORY ----------------
elif menu == "Theory":
    st.title("📚 Theory")

    st.subheader("1️⃣ Artificial Intelligence in Education")
    st.write("""
    AI in education enables personalized learning by analyzing 
    student data, identifying weaknesses, and recommending adaptive study strategies.
    """)

    st.subheader("2️⃣ Rule-Based Recommendation System")
    st.write("""
    Our system uses a rule-based logic:

    Priority Score = 100 - Subject Score
    """)

    st.subheader("3️⃣ Adaptive Learning Concept")
    st.write("""
    Higher priority subjects receive more allocated time.
    This mimics intelligent decision-making.
    """)

# ---------------- PRINCIPLE ----------------
elif menu == "Principle":
    st.title("⚙ Working Principle")

    st.write("""
    Step 1: Student enters subject marks  
    Step 2: System calculates priority score  
    Step 3: Time allocation based on priority ratio  
    Step 4: Study timetable generated  
    Step 5: Quiz evaluates learning  
    Step 6: Feedback collected  
    """)

    st.code("Priority Score = 100 - Subject Score")

# ---------------- AI STUDY PLANNER ----------------
elif menu == "AI Study Planner":
    st.title("🗓 AI Study Planner")

    subjects_input = st.text_input("Enter subjects (comma separated)")
    total_hours = st.number_input("Available Study Hours per Day", 1, 12)

    if subjects_input:
        subjects = [s.strip() for s in subjects_input.split(",")]
        scores = []
        priorities = []

        for sub in subjects:
            score = st.number_input(f"Enter marks for {sub}", 0, 100)
            scores.append(score)
            priorities.append(100 - score)

        if st.button("Generate Smart Timetable"):
            total_priority = sum(priorities)

            st.subheader("📌 AI Generated Study Schedule")

            for i in range(len(subjects)):
                allocated_time = (priorities[i] / total_priority) * total_hours
                st.write(f"{subjects[i]} → {round(allocated_time, 2)} hours")

            if total_hours > 8:
                st.warning("⚠ Burnout Risk Detected! Consider taking breaks.")

# ---------------- WEAKNESS ANALYZER ----------------
elif menu == "Weakness Analyzer":
    st.title("📊 Weak Subject Analyzer")

    subjects = ["Math", "Physics", "AI", "Signals"]
    scores = [60, 45, 80, 50]

    df = pd.DataFrame({
        "Subject": subjects,
        "Score": scores
    })

    st.bar_chart(df.set_index("Subject"))

    weakest = subjects[scores.index(min(scores))]
    st.error(f"🔎 Weakest Subject Detected: {weakest}")

# ---------------- SMART SUGGESTIONS ----------------
elif menu == "Smart Suggestions":
    st.title("💡 AI Smart Suggestions")

    score = st.slider("Select your subject score", 0, 100)

    if score < 40:
        st.error("Revise fundamentals daily + watch concept videos.")
    elif score < 60:
        st.warning("Practice numericals + weekly mock tests.")
    elif score < 80:
        st.info("Strengthen understanding + solve previous papers.")
    else:
        st.success("Excellent performance! Maintain with revision.")

# ---------------- QUIZ ----------------
elif menu == "Quiz":
    st.title("📝 Quick Assessment Quiz")

    score = 0

    q1 = st.radio("AI stands for?",
                  ["Artificial Input", "Artificial Intelligence", "Auto Instruction"])

    q2 = st.radio("Priority Score formula?",
                  ["Score + 100", "100 - Score", "Score / 100"])

    if st.button("Submit Quiz"):
        if q1 == "Artificial Intelligence":
            score += 1
        if q2 == "100 - Score":
            score += 1

        st.success(f"Your Score: {score}/2")

# ---------------- FEEDBACK ----------------
elif menu == "Feedback":
    st.title("💬 Feedback Form")

    name = st.text_input("Your Name")
    rating = st.slider("Rate this Virtual Lab", 1, 5)
    comments = st.text_area("Suggestions")

    if st.button("Submit Feedback"):
        feedback_data = pd.DataFrame([[name, rating, comments]],
                                     columns=["Name", "Rating", "Comments"])

        if os.path.exists("feedback.csv"):
            feedback_data.to_csv("feedback.csv", mode='a', header=False, index=False)
        else:
            feedback_data.to_csv("feedback.csv", index=False)

        st.success("Thank you for your feedback!")
