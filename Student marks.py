#Student Marks Calculator

name= input("Enter the student name: ")
math= float(input("Enter the maths marks: "))
ai= float(input("Enter the Ai marks: "))
cyber=float(input("Enter the cyber marks: "))

    
result= math + ai + cyber
percentage= (result/300)*100


print("\nStudent Name:", name)
print("Total Marks:", result)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")