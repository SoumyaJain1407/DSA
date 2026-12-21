n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))

value=int(input('enter the no u wanna remove: '))

def removeElement(nums, val):
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k

print(removeElement(l1,value))