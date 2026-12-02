def recursive_sum(nums):
    if nums == []:
        soma = 0
    else:
        soma = nums[0] + recursive_sum(nums[1:])
    return soma

print(recursive_sum([1, 2, 3, 4]))