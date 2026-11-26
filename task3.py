num = [12, 75, 43, 88, 5, 60, 91, 34, 50]

even = []
odd = []
total = 0
greater_50 = 0

big = num[0]
small = num[0]

for n in num:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

    total = total + n

    if n > 50:
        greater_50 = greater_50 + 1

    if n > big:
        big = n

    if n < small:
        small = n

print("Even numbers:", even)
print("Odd numbers:", odd)
print("Sum:", total)
print("Count > 50:", greater_50)
print("Biggest number:", big)
print("Smallest number:", small)