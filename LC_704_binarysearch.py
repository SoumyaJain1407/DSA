n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))
to_find = int(input('number to find: '))
def search(nums, target):
        low = 0
        high = n1 - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                low = mid + 1

            else:
                high = mid - 1

        return -1
print(search(l1,to_find))