def remove_duplicates(nums):
    nums=list(dict.fromkeys(nums))
    return nums



vars=(1,2,3,3,4,4,5,6,7,7)

rem=remove_duplicates(vars)

print(rem)

   

