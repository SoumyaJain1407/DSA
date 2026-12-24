n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))
def firstMissingPositive(nums):
        n = len(nums)

        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1
print(firstMissingPositive(l1))