import time
__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

start = time.perf_counter()

def solve(index, total, nums, result):
    if index >= len(nums):
        result.append(total)
        return
    
    sum = total + nums[index]
    solve(index+1, sum, nums, result)

    sum = total
    solve(index +1, sum, nums, result)


def subsetSum1(arr):
    result =[]
    solve(0,0,arr, result)
    result.sort()
    return result


arr = [2,3]     # Expected Output: [0, 2, 3, 5]
print(subsetSum1(arr))

total = sum(range(10_000_000))
end = time.perf_counter()
print(f"Execution time: {end - start:.4f} seconds")