l1 = list(map(int, input("Enter first number digits in reverse order: ").split()))
l2 = list(map(int, input("Enter second number digits in reverse order: ").split()))

result = []
carry = 0
i = 0

while i < len(l1) or i < len(l2) or carry:
    sum = carry

    if i < len(l1):
        sum += l1[i]

    if i < len(l2):
        sum += l2[i]

    carry = sum // 10
    digit = sum % 10

    result.append(digit)
    i += 1

print("Result:", result)