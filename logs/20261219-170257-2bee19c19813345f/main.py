nums = eval(input())
for i in range(len(nums)):
  for j in range(i+1,len(nums)):
    if nums[i] < nums[i-1] or nums[i] > nums[i+1]:
      nums.remove(nums[i])
print(len(nums))