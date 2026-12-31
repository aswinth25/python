class negativeError():
    pass
try:
    num = int(input("enter a number "))
    if num<0:
        raise negativeError("NEgative number not allowed")
    else:
        print("positive number")

except negativeError as e:
    print(e)
