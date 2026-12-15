
# Student Marks Calculator

print("STUDENT MARKS CALCULATOR")

# Enter student name
name = input("Enter student name: ")

# Enter marks of five subjects
m1 = int(input("Enter marks for English: "))
m2 = int(input("Enter marks for Maths: "))
m3 = int(input("Enter marks for Science: "))
m4 = int(input("Enter marks for Computer: "))
m5 = int(input("Enter marks for DBMS: "))

# Calculate total marks
total = m1 + m2 + m3 + m4 + m5

# Calculate percentage
percentage = total / 5

# Display result
print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Total Marks:", total, "out of 500")
print("Percentage:", percentage, "%")

# Check pass or fail
if m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
  
