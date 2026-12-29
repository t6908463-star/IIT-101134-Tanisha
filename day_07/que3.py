
import os
from dotenv import load_dotenv

from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()

# ---------------------------------
# Sample Library Database
# ---------------------------------

books = {
    "python programming": {
        "available": True,
        "issued_to": None
    },
    "java programming": {
        "available": False,
        "issued_to": "Rahul"
    },
    "machine learning": {
        "available": True,
        "issued_to": None
    },
    "artificial intelligence": {
        "available": True,
        "issued_to": None
    }
}


# ---------------------------------
# TOOL 1: Search Book
# ---------------------------------

@tool
def search_book(title: str) -> str:
    """Search for a book in the library using its title."""

    for book in books:
        if title.lower() in book.lower():
            return f"Book found: {book}"

    return "Book not found in library."


# ---------------------------------
# TOOL 2: Check Availability
# ---------------------------------

@tool
def check_availability(title: str) -> str:
    """Check whether a particular book is available."""

    title = title.lower()

    if title not in books:
        return "Book not found."

    if books[title]["available"]:
        return f"{title} is available."

    return f"{title} is currently issued to {books[title]['issued_to']}."


# ---------------------------------
# TOOL 3: Issue Book
# ---------------------------------

@tool
def issue_book(title: str, student_name: str) -> str:
    """Issue an available book to a student."""

    title = title.lower()

    if title not in books:
        return "Book not found."

    if not books[title]["available"]:
        return "Sorry, book is not available."

    books[title]["available"] = False
    books[title]["issued_to"] = student_name

    return f"{title} successfully issued to {student_name}."


# ---------------------------------
# TOOL 4: Return Book
# ---------------------------------

@tool
def return_book(title: str, student_name: str) -> str:
    """Return a book issued to a student."""

    title = title.lower()

    if title not in books:
        return "Book not found."

    if books[title]["available"]:
        return "This book is not currently issued."

    if books[title]["issued_to"].lower() != student_name.lower():
        return "This book was not issued to this student."

    books[title]["available"] = True
    books[title]["issued_to"] = None

    return f"{title} successfully returned by {student_name}."


# ---------------------------------
# Logging Middleware
# ---------------------------------

def logging_middleware(state, runtime):
    print("\n========== AGENT LOG ==========")

    print("Message History:")

    for message in state["messages"]:
        print(message)

    print("================================\n")

    return None


# ---------------------------------
# Create Library Agent
# ---------------------------------

library_agent = create_agent(
    model="openai:gpt-4.1-mini",
    tools=[
        search_book,
        check_availability,
        issue_book,
        return_book
    ],
    system_prompt="""
    You are a Library Assistant Agent.

    Help students with library operations.

    Rules:
    1. Search books using search_book.
    2. Check availability using check_availability.
    3. Issue books using issue_book.
    4. Return books using return_book.
    5. Never claim an operation succeeded unless the tool confirms it.
    6. Ask for missing information before issuing or returning a book.
    """,
    middleware=[logging_middleware]
)


# ---------------------------------
# Run Agent
# ---------------------------------

print("===== LIBRARY ASSISTANT AGENT =====")

while True:

    query = input("\nYou: ")

    if query.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    response = library_agent.invoke(
        {
            "messages": [
                {"role": "user", "content": query}
            ]
        }
    )

    print("\nAssistant:")

    print(response["messages"][-1].content)

    print("\n===== MESSAGE HISTORY =====")

    for message in response["messages"]:
        print(message)
