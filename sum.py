def twoSum(nums, target):
    num_map = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in num_map:
            return [num_map[complement], i]

        num_map[num] = i

# Taking user input
nums = list(map(int, input("Enter numbers (space-separated): ").split()))
target = int(input("Enter target value: "))

result = twoSum(nums, target)

if result:
    print("Output:", result)
else:
    print("No solution found")