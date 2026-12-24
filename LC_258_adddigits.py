n = int(input('enter num: '))
def addDigits(num):
    count = len(str(abs(num)))
    digit = num%10
    temp = num//10
    ans = 0
    while count > 0:
        ans += digit
        digit = temp%10
        count -= 1
        temp = temp//10
    if len(str(abs(ans))) == 1:
        return ans
    else:
        return addDigits(ans)
    return ans
print(addDigits(n))