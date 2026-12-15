num = list(map(int, input("Enter list of numbers: ").split(",")))       # what it does input().split()--> it takes input from the user and splits it into a list of strings based on the delimiter ",". Then, map(int, ...) converts each string in the list to an integer. Finally, list(...) converts the map object to a list of integers.
even = 0
odd = 0
for n in num:
    if n%2==0:
        even += 1
    else:
        odd += 1
print("Total number of evens: ",even)
print("Total number of odds: ",odd)






