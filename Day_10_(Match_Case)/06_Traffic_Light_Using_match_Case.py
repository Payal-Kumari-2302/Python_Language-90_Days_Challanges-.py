#Write a program to identify traffic lights (Red, Yellow, Green).
Traffic_Light = input("Enter any traffic light:->")
match Traffic_Light:
    case "Red":
        print("Stop")
    case "Yellow":
        print("Wait / Be ready")
    case "Green":
        print("Go")
    case _:
        print("Invalid Traffic Light")

#Output
Enter any traffic light:->Green
Go


#Method_2

Traffic_Light = "Red"
match Traffic_Light:
    case "Red":
        print("Stop")
    case "Yellow":
        print("Wait / Be ready")
    case "Green":
        print("Go")
    case _:
        print("Invalid Traffic Light")


#Output
Stop
