#Landon Gordon
#April 14, 2026

student_ID = input("Do You Have A Student ID? (Please Enter Yes/No): ").upper()
library_card = input("Do You Have A Library Card? (Please Enter Yes/No): ").upper()

if student_ID == "YES" or library_card == "YES":
    print("You May Enter The Library!")
else:
    print("You May Not Enter The Library")