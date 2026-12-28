
# Practical 14
# University Course Advisory System
# Recommend elective courses based on student interests and skills

# Available elective courses
courses = {
    "Artificial Intelligence": {
        "interests": ["ai", "automation", "robotics"],
        "skills": ["python", "problem solving"]
    },
    "Machine Learning": {
        "interests": ["ai", "data science", "prediction"],
        "skills": ["python", "mathematics"]
    },
    "Web Development": {
        "interests": ["web", "design", "development"],
        "skills": ["html", "css", "javascript"]
    },
    "Cyber Security": {
        "interests": ["security", "hacking", "networking"],
        "skills": ["networking", "programming"]
    },
    "Data Science": {
        "interests": ["data science", "statistics", "analysis"],
        "skills": ["python", "mathematics", "statistics"]
    },
    "Cloud Computing": {
        "interests": ["cloud", "technology", "networking"],
        "skills": ["networking", "programming"]
    }
}

print("===================================")
print(" UNIVERSITY COURSE ADVISORY SYSTEM")
print("===================================")

# Get student details
name = input("\nEnter student name: ")

interests = input(
    "Enter your interests (comma separated): "
).lower().split(",")

skills = input(
    "Enter your skills (comma separated): "
).lower().split(",")

# Remove extra spaces
interests = [item.strip() for item in interests]
skills = [item.strip() for item in skills]

# Calculate course recommendation scores
recommendations = {}

for course, details in courses.items():

    interest_score = len(
        set(interests) & set(details["interests"])
    )

    skill_score = len(
        set(skills) & set(details["skills"])
    )

    total_score = interest_score + skill_score

    if total_score > 0:
        recommendations[course] = total_score

# Display recommendations
print("\n-----------------------------------")
print("Student Name:", name)
print("Recommended Elective Courses")
print("-----------------------------------")

if recommendations:

    sorted_courses = sorted(
        recommendations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for course, score in sorted_courses:
        print(course, "- Match Score:", score)

else:
    print("No matching courses found.")
    print("Try entering different interests or skills.")

print("\nThank you for using the Course Advisory System!")
===================================
 UNIVERSITY COURSE ADVISORY SYSTEM
===================================

Enter student name: Aditi
Enter your interests (comma separated): ai, data science
Enter your skills (comma separated): python, mathematics

-----------------------------------
Student Name: Aditi
Recommended Elective Courses
-----------------------------------
Machine Learning - Match Score: 4
Data Science - Match Score: 4
Artificial Intelligence - Match Score: 2

Thank you for using the Course Advisory System!
