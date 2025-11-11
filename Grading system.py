
marks = int(input("Enter your marks: "))
if marks >=90:
    print("Your Grade is A+")
elif marks < 90 and marks >= 80:
    print("Your Grade is A")
elif marks < 80 and marks >= 75:
    print("Your Grade is B+")
elif marks < 75 and marks >= 70:
    print("Your Grade is B")
elif marks < 70 and marks >= 65:
    print("Your Grade is C+")
elif marks < 65 and marks >= 60:
    print("Your Grade is C")
elif marks < 60 and marks >= 50:
    print("Your Grade is D+")
elif marks < 50 and marks >= 35:
    print("Your are just passed")
elif marks < 35:
    print("Your are fail")
else:
    print("Given data is not valid")
