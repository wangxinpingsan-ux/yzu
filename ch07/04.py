def target_nums (nums,target):
    a=[]
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                a.append(i)
                a.append(j)
                return a
nums=input("enter ")
nums=[int(i) for i in nums.split()]
target=int(input("enter target "))
print(target_nums(nums,target))

