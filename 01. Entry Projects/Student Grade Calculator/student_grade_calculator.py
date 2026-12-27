input_score = float(input("Enter score: "))


if input_score > 100 or input_score < 0:
    print("\nPlease enter a valid score between 0 and 100!")

elif input_score >= 90:
    print("\nGrade: A")
    print("Status: Pass")

elif input_score >= 80:
    print("\nGrade: B")
    print("Status: Pass")

elif input_score >= 70:
    print("\nGrade: C")
    print("Status: Pass")

elif input_score >= 60:
    print("\nGrade: D")
    print("Status: Pass")

else:
    print("\nGrade: F")
    print("Status: Fail")