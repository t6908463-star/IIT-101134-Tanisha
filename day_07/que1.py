
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Sample student database
students = {
    "101": {
        "name": "Rahul",
        "roll_no": "101",
        "marks": {
            "Python": 85,
            "Java": 78,
            "DBMS": 90
        }
    },
    "102": {
        "name": "Priya",
        "roll_no": "102",
        "marks": {
            "Python": 35,
            "Java": 25,
            "DBMS": 40
        }
    },
    "103": {
        "name": "Amit",
        "roll_no": "103",
        "marks": {
            "Python": 60,
            "Java": 70,
            "DBMS": 65
        }
    }
}


# TOOL 1: Search Student
@tool
def search_student(roll_no: str) -> str:
    """Search student details using roll number."""

    student = students.get(roll_no)

    if student:
        return (
            f"Name: {student['name']}, "
            f"Roll Number: {student['roll_no']}"
        )

    return "Student not found."


# TOOL 2: Check Marks
@tool
def check_marks(roll_no: str) -> str:
    """Get subject-wise marks of a student using roll number."""

    student = students.get(roll_no)

    if not student:
        return "Student not found."

    return str(student["marks"])


# TOOL 3: Calculate Percentage
@tool
def calculate_percentage(roll_no: str) -> str:
    """Calculate percentage of a student using roll number."""

    student = students.get(roll_no)

    if not student:
        return "Student not found."

    marks = student["marks"]

    total_marks = sum(marks.values())
    maximum_marks = len(marks) * 100

    percentage = (total_marks / maximum_marks) * 100

    return f"Percentage: {percentage:.2f}%"


# TOOL 4: Check Result
@tool
def check_result(roll_no: str) -> str:
    """Check whether student has passed or failed.
    Passing marks are 35 in each subject.
    """

    student = students.get(roll_no)

    if not student:
        return "Student not found."

    marks = student["marks"]

    for subject, mark in marks.items():
        if mark < 35:
            return "FAIL"

    return "PASS"


# Register all tools
tools = [
    search_student,
    check_marks,
    calculate_percentage,
    check_result
]


# Create Student Assistant Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a Student Assistant Agent.

    Help users retrieve student information using roll number.

    You have four tools:
    1. Search Student
    2. Check Marks
    3. Calculate Percentage
    4. Check Result

    Rules:
    - Always ask for roll number if it is missing.
    - Use tools to retrieve student information.
    - Never invent student details or marks.
    - If student is not found, inform the user.
    - For a complete student report, use all four tools.
    - Explain the result in simple English.
    """
)


# Main application
print("===== STUDENT ASSISTANT AGENT =====")
print("Enter 'exit' to stop.")

while True:

    question = input("\nAsk your question: ")

    if question.lower() == "exit":
        print("Thank you!")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:")

    print(response["messages"][-1].content)
