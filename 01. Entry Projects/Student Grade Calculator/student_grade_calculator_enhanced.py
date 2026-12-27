input_score = float(input("Enter score: "))

if input_score > 100 or input_score < 0:
    print("Please enter a valid score!")

else:
    if input_score >= 90:
        print("Grade A")
    elif input_score >= 80:
        print("Grade B")
    elif input_score >= 70:
        print("Grade C")
    else:
        print("Grade F")

    if input_score >= 60:
        print("Status: Pass")
    else:
        print("Status: Fail")