x=int(input("how many number in the list? "))
n=[]
for i in range(x):
     n.append(int(input(f"enter {i+1}th element: ")))
def majorityElement(nums):
        
        temp_count = 0
        ans = 0
        for i in nums:
            if temp_count == 0:
                ans = i

            if i == ans:
                temp_count+=1
            else:
                temp_count-=1
        return ans
print(majorityElement(n))