A= list(map(int, input ("Enter Numbers seperated by space: ").split()))
Even_Count=0
Odd_Count=0
for i in A:
    if i%2==0:
        Even_Count= Even_Count +1
    else:
        Odd_Count= Odd_Count +1
print(abs(Even_Count - Odd_Count))