n=int(input("Enter a number: "))
order=len(str(n))
s=sum(int(digit)**order for digit in str(n))
if n==s:
    print("The number is armstrong number")
else:
    print("The number not a armstrong number")