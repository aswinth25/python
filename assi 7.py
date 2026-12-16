
##def display( **elements ):
##    print( elements )
##
##
##display(rollno=1, name="arjun")
##display(rollno=2, name="bijju", mark=100)


##lambda function
##
##
##
##result1 = lambda a:a*100
##
##result2 = lambda a, b: a*b
##
##print( result1(1000) )
##
##print( result2(100,200) )



##re= lambda q: q-98
##print(re(4o))


def factorial (number):
    if number ==1:
        return 0
    else:
        result = number * factorial(number-1)
    return result
output = factorial(5)
print(output)
