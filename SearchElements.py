A = list(map(int, input("Enter numbers separated by space: ").split()))
B= int(input("Enter the element to Search: "))
if B in A:
    print("1")
else:
    print("0")