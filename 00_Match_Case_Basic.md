Match Case:-

Match-case is a conditional statement in Python used to match a value with different patterns. It is similar to the switch statement in other programming languages.

Syntax;_

match variable:
    case value1:
        statement
    case value2:
        statement
    case _:
        default_statement



  Example:-

day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")


Output:-
Tuesday




    
        print("Wednesday")
    case _:
        print("Invalid Day")
