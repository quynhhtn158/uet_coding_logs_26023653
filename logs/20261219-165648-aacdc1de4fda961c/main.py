nums = eval(input())
m = []
for i in range(len(nums)):
  if nums[i] > nums[i-1] and nums[i] < nums[i+1]:
    m.append(nums[i])
print(len(m))