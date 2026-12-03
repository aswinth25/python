#ladder if else
lang=input("Enter your fav coading lang :")
if lang =="java" :
    print (" MY fav lang is java")
elif lang == "python":
    print (" MY fav lang is python")
elif lang == "c++" :
    print (" MY fav lang is c++")
else :
    print (" Others")

#nested if else

age = int ( input("Enter your age :"))
if age >= 18 :
    lic =input("Have driving licence")
    if lic == "yes" :
        print ("licence is available")
    else :
        print ("licence is not available")
else :
    print ("Not eligible")


#match case

num1 = int ( input("Enter A :"))
operation = input ("Enter the operation")
num2 = int ( input("Enter b :"))

match operation:
    case "+":
        print("addition =", num1  + num2)
    case "-":
        print("Subtraction =", num1  - num2)
    case "*":
        print("Multipulation =", num1  * num2)
    case "/":
        print("division =", num1  / num2)
    case _:
        print(invaild)
    

        
    
