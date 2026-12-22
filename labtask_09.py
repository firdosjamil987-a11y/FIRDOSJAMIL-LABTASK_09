
# Function to calculate average
def calculate_average(marks):
    return sum(marks) / len(marks)


# Function to calculate grade
def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


# Function to display student result
def print_result(name, marks):
    total = sum(marks)
    average = calculate_average(marks)
    grade = get_grade(average)

    print("Name:", name)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)


# Test the program
print_result("Ali", [80, 70, 90])
