A= list(map(int, input("Enter Numbers seperated by space: ").split()))
B=[ ]
Reverse_A= A[::-1]
for i in Reverse_A :
    B.append (i)
print(B)