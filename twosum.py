def twosum():
    nums=[2,7,11,15]
    target=9
    i=0
    while i<=3:
        if nums[i]+nums[i+1]==target:
            print(nums[i],nums[i+1])
        i+=1
    return True
        

