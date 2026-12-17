#Create a grade checker (A, B, C, D).

grade = int(input("Enter your marks: "))

match grade:
    case x if x >= 91:
        print("+A")
    case x if 80 <= x <= 90:
        print("A")
    case x if 60 <= x <= 79:
        print("B")
    case x if 40 <= x <= 59:
        print("C")
    case x if 33 <= x <= 39:
        print("D")
    case _:
        print("Fail")


#Output
Enter your marks: 85
A
