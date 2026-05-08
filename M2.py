nums=[9, 2, 11, 7, 11, 3]
largest=nums[0]
second=nums[0]
i=1
while i<len(nums):
    if nums[i]>largest:
        second=largest
        largest=nums[i]
    elif nums[i]!=largest and (second == largest or nums[i] > second):
        second=nums[i]
    i=i+1
print("Second largest distinct =", second)
