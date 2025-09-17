A = list(map(int, input("Enter numbers separated by space: ").split()))

total_sum = 0
for num in A:
    for digit in str(num):
        total_sum = total_sum + int(digit)

print("Sum of digits of all elements:", total_sum)
