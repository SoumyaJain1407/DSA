x=int(input("how many number in the array? "))
n=[]
for i in range(x):
     n.append(int(input(f"enter {i+1}th element: ")))
def sortArray(nums):
    if len(nums) == 0 or len(nums) == 1:
        return nums
    mid_index = len(nums)//2
    left_elements = sortArray(nums[:mid_index])
    right_elements = sortArray(nums[mid_index:])
    return merge_elements(left_elements,right_elements)
def merge_elements(x,y):
    ans = []
    i=0
    j=0
    while i<len(x) and j<len(y):
        if x[i]<y[j]:
            ans.append(x[i])
            i+=1
        else:
            ans.append(y[j])
            j+=1
    ans+=x[i:]
    ans+=y[j:]
    return ans
print(sortArray(n))