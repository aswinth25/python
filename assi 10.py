class myclass1:
    def inp(obj):
        obj.a=int(input("a:"))
        obj.b=int(input("b:"))

class myclass2(myclass1):
    def add(obj):
        obj.c=obj.a+obj.b
        print("addd :",obj.c)
class myclass3(myclass2):
    def sub(obj):
        obj.c=obj.a-obj.b
        print("sub :",obj.c)

m3=myclass3()
m3.inp()
m3.add()
m3.sub()
