length = int(input("enter no of numbers: "))
tar=int(input("enter target: "))
n=[]
for i in range(length):
     n.append(int(input("enter num: ")))
def searchInsert(nums:list[int], target):
        for i in range(len(nums)):
            if nums[i]>=target:
                return i
        return len(nums)
print(searchInsert(n,tar))