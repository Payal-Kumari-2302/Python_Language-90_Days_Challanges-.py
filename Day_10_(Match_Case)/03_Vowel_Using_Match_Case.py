# #Vowel Checker: Write a program to identify vowels (a, e, i, o, u) using match-case.

 character = input("Enter any character: ")

 match character:
     case "a" | "A":
         print("A is a Vowel")
     case "e" | "E":
         print("E is a Vowel")
     case "i" | "I":
         print("I is a Vowel")
     case "o" | "O":
         print("O is a Vowel")
     case "u" | "U":
        print("U is a Vowel")
     case _:
         print("Not a Vowel")
#Output
Enter any character: a
A is a Vowel

#Method_2

character = 'a'

match character:
    case "a" | "A":
        print("A is a Vowel")
    case "e" | "E":
        print("E is a Vowel")
    case "i" | "I":
        print("I is a Vowel")
    case "o" | "O":
        print("O is a Vowel")
    case "u" | "U":
        print("U is a Vowel")
    case _:
        print("Not a Vowel")

#Output
A is a Vowel
