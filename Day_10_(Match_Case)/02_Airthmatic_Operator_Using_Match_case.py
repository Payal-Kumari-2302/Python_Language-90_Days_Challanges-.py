a = int(input("Enter 1st Number:-"))
b = int(input("Enter 2nd Number:-"))
operator = (input("Enter any operator(+,-,*,/)"))
match operator:
    case '+':
        print("Addition",a+b)
    case '-':
        print("Substraction",a-b)
    case '*':
        print("Multiplication",a*b)
    case '/':
        print("Division",a/b)
    case _:
        print("Invalid Operator")

#Output
Enter 1st Number:-2 
Enter 2nd Number:-3
Enter any operator(+,-,*,/)+
Addition 5


#Method
a = 2
b = 3
operator = (input("Enter any operator(+,-,*,/)"))
match operator:
    case '+':
        print("Addition",a+b)
    case '-':
        print("Substraction",a-b)
    case '*':
        print("Multiplication",a*b)
    case '/':
        print("Division",a/b)
    case _:
        print("Invalid Operator")

#Output
Enter 1st Number:-2 
Enter 2nd Number:-3
Enter any operator(+,-,*,/)+
Addition 5
