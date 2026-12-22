n1=int(input('no of elements in l1: '))

l1=[]
for i in range(n1):
    l1.append(int(input('enter no: ')))
def maxArea(height):
    ans = 0
    ans_low = 0
    ans_high = 0

    for i in range(len(height)):
        for j in range(i+1, len(height)):
            area = min(height[i], height[j]) * (j-i)

            if area > ans:
                ans = area
                ans_low = i
                ans_high = j

    return ans
print(maxArea(l1))