number = int(input("enter no off numbers: "))
n = []
for i in range(number):
     n.append(int(input("enter num: ")))
def singleNumber(nums):
        for i in nums:
            if nums.count(i)==1:
                return i
print(singleNumber(n))