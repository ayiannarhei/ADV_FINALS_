print("=== Welcome to the Enrollment System ===")

full_name = input("Enter Full Name:")
address = input("Enter Address:")
age = int(input("Enter Age:"))
print("\nAvailable Courses:")
print("1. BSIT")
print("2. BSCS")
print("3. BSEMC")

course_choice = input("Select Course (1-3): ")

if course_choice == "1":
	course = "BSIT"
elif course_choice == "2":
	course = "BSCS"
else:
	course = "BSEMC"

subjects = int(input("Enter Number of Subjects: "))
rate_per_subject = 1500
total_payment = subjects * rate_per_subject

print("\n=== Enrollment Summary ===")
print("Name:", full_name)
print("Address:", address)
print("Age:", age)
print("Course:", course)
print("Subjects:", subjects)
print("Total Payment: PHP", total_payment)
