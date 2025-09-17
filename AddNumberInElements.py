A= list(map(int, input("Enter numbers seperated by space: ").split()))
B= int(input("Enter a number: "))

Arr=[ ]
for i in A:
    Arr.append (i+B)
print(Arr)