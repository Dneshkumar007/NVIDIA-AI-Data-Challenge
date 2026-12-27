name = input("Enter your name: ")
age = int(input("Enter your age: "))

mark1 = float(input("Enter mark 1: "))
mark2 = float(input("Enter mark 2: "))
mark3 = float(input("Enter mark 3: "))

average = (mark1 + mark2 + mark3) / 3

print("\n--- Student Details ---")
print("Name:", name)
print("Age:", age)
print("Average:", average)

print(type(name))
print(type(age))
print(type(average))