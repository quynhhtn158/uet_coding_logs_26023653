nums = eval(input())
m = []
for i in range(len(nums)):
  if nums[i] < nums[i-1] or nums[i] > nums[i+1]:
    nums.remove(nums[i])
print(len(nums))