# Function to calculate results
def calculate_results(marks):
    total = sum(marks)
    percentage = total / len(marks)

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 35:
        grade = "C"
    else:
        grade = "Fail"

    return total, percentage, grade


# Taking input outside the function
marks = []
num_subjects = int(input("Enter number of subjects: "))
for i in range(num_subjects):
    score = int(input(f"Enter marks for subject : "))
    marks.append(score)

# Calling function and getting results
total, percentage, grade = calculate_results(marks)

# Printing results
print(f"\nYour total marks: {total}")
print(f"Your percentage: {percentage:.2f}%")
print(f"Your grade: {grade}")
