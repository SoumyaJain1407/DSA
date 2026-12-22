n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))
def containsDuplicate(nums):
        temp = set()

        for i in nums:
            if i in temp:
                return True
            temp.add(i)

        return False   
print(containsDuplicate(l1))