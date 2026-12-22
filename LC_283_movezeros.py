n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))
def moveZeroes(nums):
        a = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[a] = nums[a], nums[i]
                a += 1
        return nums       
print(moveZeroes(l1))