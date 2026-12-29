
import os
from datetime import datetime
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

# Sample bank database
accounts = {
    "1001": {
        "name": "Rahul",
        "balance": 10000.0,
        "transactions": []
    },
    "1002": {
        "name": "Priya",
        "balance": 15000.0,
        "transactions": []
    }
}


# TOOL 1: Check Balance
@tool
def check_balance(account_no: str) -> str:
    """Check the current balance of a bank account."""

    account = accounts.get(account_no)

    if not account:
        return "Account not found."

    return (
        f"Account Holder: {account['name']}\n"
        f"Current Balance: Rs. {account['balance']:.2f}"
    )


# TOOL 2: Deposit Money
@tool
def deposit_money(account_no: str, amount: float) -> str:
    """Deposit money into a bank account."""

    account = accounts.get(account_no)

    if not account:
        return "Account not found."

    if amount <= 0:
        return "Deposit amount must be greater than zero."

    # Add amount to balance
    account["balance"] += amount

    # Save transaction
    account["transactions"].append({
        "type": "Deposit",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return (
        f"Successfully deposited Rs. {amount:.2f}.\n"
        f"Updated Balance: Rs. {account['balance']:.2f}"
    )


# TOOL 3: Withdraw Money
@tool
def withdraw_money(account_no: str, amount: float) -> str:
    """Withdraw money from a bank account."""

    account = accounts.get(account_no)

    if not account:
        return "Account not found."

    if amount <= 0:
        return "Withdrawal amount must be greater than zero."

    # Check available balance
    if amount > account["balance"]:
        return "Insufficient balance."

    # Deduct amount from balance
    account["balance"] -= amount

    # Save transaction
    account["transactions"].append({
        "type": "Withdrawal",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return (
        f"Successfully withdrawn Rs. {amount:.2f}.\n"
        f"Remaining Balance: Rs. {account['balance']:.2f}"
    )


# TOOL 4: Transaction History
@tool
def transaction_history(account_no: str) -> str:
    """Display the recent transactions of a bank account."""

    account = accounts.get(account_no)

    if not account:
        return "Account not found."

    transactions = account["transactions"]

    if not transactions:
        return "No transactions available."

    # Display last 5 transactions
    recent = transactions[-5:]

    result = "Recent Transactions:\n"

    for transaction in reversed(recent):
        result += (
            f"\nType: {transaction['type']}"
            f"\nAmount: Rs. {transaction['amount']:.2f}"
            f"\nDate: {transaction['date']}\n"
        )

    return result


# Register all four tools
tools = [
    check_balance,
    deposit_money,
    withdraw_money,
    transaction_history
]

# Create Banking Assistant Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a Banking Assistant Agent.

    Help users with banking operations.

    Available tools:
    1. Check Balance
    2. Deposit Money
    3. Withdraw Money
    4. Transaction History

    Rules:
    - Always ask for account number if missing.
    - Always ask for amount if missing.
    - Never invent account details or balances.
    - Use tools to perform banking operations.
    - Do not allow negative or zero deposits and withdrawals.
    - Do not allow withdrawal if balance is insufficient.
    - Report the result in simple English.
    - Never claim a transaction succeeded unless the tool confirms it.
    """
)


# Main application
print("===== BANKING ASSISTANT AGENT =====")
print("Available accounts: 1001, 1002")
print("Type 'exit' to stop.")

while True:

    question = input("\nAsk your banking question: ")

    if question.lower() == "exit":
        print("Thank you for using Banking Assistant!")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:")
    print(response["messages"][-1].content)
