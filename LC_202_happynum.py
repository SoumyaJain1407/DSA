num = int(input("enter number: "))
def isHappy(n):
    temp = []
    while n!=1 and n not in temp:
        temp.append(n)
        temp_num=0
        for i in str(n):
            temp_num=temp_num+int(i)**2
        n = temp_num
    return n==1
print(isHappy(num))