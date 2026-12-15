# Q3:
# Given a CSV file Products.csv with columns:
# Write a Python program to:
# a) Read the CSV
# b) Print each row in a clean format
# c) Total number of rows
# d) Total number of products priced above 500
# e) Average price of all products
# f) List all products belonging to a specific category (user input)
# g) Total quantity of all items in stock/


import csv

with open("Products.csv","r") as file:
    reader = csv.DictReader(file)
    products = list(reader)

total_rows=len(products)
above_500=0
total_price=0
total_quantity=0

for row in products:
    print("Product: ", row["Product"])
    print("Category: ", row["Category"])
    print("Price: ", row["Price"])
    print("Quantity: ", row["Quantity"])

    price = float(row["Price"])
    quantity = int(row["Quantity"])

    if price > 500:
        above_500 += 1

    total_price += price
    total_quantity += quantity

if total_rows > 0:
    average_price = total_price / total_rows
else:
    average_price = 0

category = input("Enter category: ")

print("\nProducts in", category, "category:")

for row in products:
    if row["Category"].lower() == category.lower():
        print(row["Product"])

print("\n----- Summary -----")
print("Total rows:", total_rows)
print("Products priced above 500:", above_500)
print("Average price:", average_price)
print("Total quantity in stock:", total_quantity)
