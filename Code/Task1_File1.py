def getNumIndexForTarget(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

num_list = [1,2,3,4,5,6 ]
target = 11

numIndex = getNumIndexForTarget(num_list, target)

print(numIndex)


def getNumIndexForTarget2(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left, right]

        elif current_sum < target:
            left += 1

        else:
            right -= 1


num_list = [1, 2, 3, 4, 5, 6]
target = 11

numIndex = getNumIndexForTarget2(num_list, target)

print(numIndex)