math = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = math + python + chemistry
average = total / 3

if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
