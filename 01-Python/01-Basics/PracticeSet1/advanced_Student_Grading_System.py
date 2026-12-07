
Python = int(input("Enter Python marks: "))
Java = int(input("Enter Java marks: "))
Maths = int(input("Enter Maths marks: "))
Dbms = int(input("Enter DBMS marks: "))
Cn = int(input("Enter CN marks: "))

# Marks validation
if (Python < 0 or Python > 100 or
    Java < 0 or Java > 100 or
    Maths < 0 or Maths > 100 or
    Dbms < 0 or Dbms > 100 or
    Cn < 0 or Cn > 100):

    print("Invalid marks! Enter marks between 0 and 100.")

else:
    # Calculations
    Total = Python + Java + Maths + Dbms + Cn
    Percentage = Total / 5
    Average = Total / 5

    print("Total:", Total, "/500")
    print("Percentage:", Percentage, "%")
    print("Average:", Average)

    # Result and grade
    if (Python >= 35 and Java >= 35 and
        Maths >= 35 and Dbms >= 35 and Cn >= 35):

        print("Result: PASS")

        if Percentage >= 90:
            print("Grade: A+")
        elif Percentage >= 80:
            print("Grade: A")
        elif Percentage >= 70:
            print("Grade: B")
        elif Percentage >= 60:
            print("Grade: C")
        elif Percentage >= 50:
            print("Grade: D")
        else:
            print("Grade: F")

    else:
        print("Result: FAIL")
        print("Grade: F")
