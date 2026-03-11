
x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
op = input("Enter an operand between +,-,*,/ : ")
def addition(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    if(b==0):
       print("divisor can't be zero")
    else:
        return a/b
def main():
    if(op=='+'):
        print(addition(x,y))
    elif(op=='-'):
        print(subtraction(x,y))
    elif(op=='*'):
        print(multiplication(x,y))
    elif(op=='/'):
        print(division(x,y))
main()

    