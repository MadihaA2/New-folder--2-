# Program to check exam eligibility based on attendance

# Ask user for total classes and attended classes
total_classes = int(input("Enter total number of classes: "))
attended_classes = int(input("Enter number of classes attended: "))

# Calculate attendance percentage
attendance_percentage = (attended_classes / total_classes) * 100

print("Attendance Percentage:", attendance_percentage, "%")

# Check eligibility
if attendance_percentage >= 75:
    print("You are eligible to take the exam.")
else:
    print("You are NOT eligible to take the exam.")
