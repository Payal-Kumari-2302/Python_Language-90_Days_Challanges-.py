#Check positive, negative and zero using a guard condition.
n = int(input("Enter any number:-"))
match n:
    case n if n > 0:
        print("Positive")
    case n if n <0:
        print("Negative")
    case 0:
        print("Zero")
    case _:
        print("Invalid")


#Output
Enter any number: 10
Positive

Enter any number: -1
Negative

Enter any number: 0
Zero

Enter any number: -#
Invalid
Positive
