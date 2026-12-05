n = int(input('how many digits: '))
a = []
for i in range(n):
    a.append(int(input("enter digit: ")))
def plusOne(digits):
    num=0
    ans=0
    for i in digits:
        num=num*10+i
    ans=num+1
    ansarr = []
    for i in str(ans):
        ansarr.append(int(i))
    return ansarr
print(plusOne(a))