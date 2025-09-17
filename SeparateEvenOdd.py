A= list(map(int, input ("Enter number separated by space: ").split()))
Even= [ ]
Odd= [ ]
for i in A:
    if i%2==0:
        Even.append (i)
    else:
        Odd.append (i) 
print (Even)
print (Odd)