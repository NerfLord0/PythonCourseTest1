def getNumIndexForTarget(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

num_list = [1,2,3,4,5,6 ]
target = 11

numIndex = getNumIndexForTarget(num_list, target)

print(numIndex)