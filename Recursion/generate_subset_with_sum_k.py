from typing import List

def backtrack(subset:List[int], index:int, total:int):

    # Backtrack: if sum equals k, add a copy of the subset to result
    if total == k:
        result.append(subset.copy())
        return
    
    # Prune: If sum exceeds k, stops this path
    elif total > k:
        return
    
    # Base case: If the index is out of bounds, stop
    if index >= len(nums):
        return
    
    # Choice 1: Include the current element 
    subset.append(nums[index]) 
    sum =total + nums[index]
    backtrack(subset, index + 1, sum)

    # Bactrack: Undo the inclusion
    subset.pop()
    sum = total

    #Choice 2: Exclude the current element
    backtrack(subset, index + 1, sum)

result = []
nums = [1,2,3,4,3,2,1,1,1,1]
# nums = [5,9,4]
k = 3
backtrack([], 0, 0)
print(result)


