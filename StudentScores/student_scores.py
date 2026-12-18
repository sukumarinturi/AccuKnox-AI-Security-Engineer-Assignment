import requests
import matplotlib.pyplot as plt

url = "http://127.0.0.1:8000/students.json"

response =requests.get(url,timeout=10)

response.raise_for_status()

students = response.json()

print(students)

names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)

print("Student Names:", names)
print("Student Scores:", scores)
print("Average Score:", average)

plt.bar(names, scores, color="skyblue")

plt.xlabel("Student Names")
plt.ylabel("Test Scores")
plt.title("Student Test Score Analysis")

plt.axhline(
    average,
    color="red",
    linestyle="--",
    label="Average Score"
)

plt.ylim(0, 100)
plt.legend()
plt.tight_layout()

plt.savefig("student_scores.png")

plt.show()