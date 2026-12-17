#Write a program to print month names using numbers (1–12).

months = int("Enter any months number:->")
match months:
    case 1:
        print("January")
    case 2:
            print("February")
    case 3:
            print("March")
    case 4:
            print("April")
    case 5:
            print("May")
    case 6:
            print("June")
    case 7:
            print("July")
    case 8:
            print("August")
    case 9:
            print("September")
    case 10:
            print("October")
    case 11:
            print("November")
    case 12:
            print("December")
    case _:
            print("Invalid Moths")



#Output
Enter any months number:->2
February


#Method_2

months = 2
match months:
    case 1:
        print("January")
    case 2:
            print("February")
    case 3:
            print("March")
    case 4:
            print("April")
    case 5:
            print("May")
    case 6:
            print("June")
    case 7:
            print("July")
    case 8:
            print("August")
    case 9:
            print("September")
    case 10:
            print("October")
    case 11:
            print("November")
    case 12:
            print("December")
    case _:
            print("Invalid Moths")

#Output
February
