#Landon Gordon
#April 14, 2026

gpa = float(input("Please Enter Your GPA: "))
volunteer_hours = int(input("Please Enter Your Volunteer Hours As An Integer: "))
leadership = input("Do You Hold A Leadership Role (Please Enter Yes/No): ").lower()

if gpa >= 3.5 and (volunteer_hours >= 50 or leadership == "yes"):
    print("Congratulations! You Qualify For The Scholarship!")
else:
    print("Unfortunately, You Do Not Qualify For The Scholarship")