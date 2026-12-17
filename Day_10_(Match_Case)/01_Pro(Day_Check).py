#Day Checker: Write a program to print the day name using numbers (1–7).
Day = int(input("Enter any Day:->"))
match Day:
    case 1: 
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid Day")


#Output:-
#Enter any Day:-> 2
Tuesday


#Method_2

Day = 3
match Day:
    case 1: 
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid Day")

#Output:-
Wednesday
