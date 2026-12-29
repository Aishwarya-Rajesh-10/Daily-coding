n=int(input("Enter a value:"))
def fib(n):
    a=0
    b=1
    for i in range(n):
        print(a)

        c=a+b
        a=b
        b=c
        print(c)
fib(n)