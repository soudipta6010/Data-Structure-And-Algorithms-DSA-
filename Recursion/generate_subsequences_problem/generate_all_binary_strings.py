# Generate all binary strings


def solve(index, flag, numbers, result):
    # Base case: If we've filled all positions, add to result
    if index >= len(numbers):
        result.append("".join(numbers)) # Convert array to string
        return

    # Choice 1: Always place '0' at current position
    numbers[index] = "0"
    solve(index + 1, True, numbers, result) # Next position can have 0 or 1

    # Choice 2: Place '1' only if flag is True (no consecutive 1's)
    if flag == True:
        numbers[index] = "1"
        solve(index+1, False, numbers, result)  # Next position can only have 0
        # numbers[index] = "0"  # Backtrack: reset to "0" for clean slate(no need)


def generateBinaryStrings(n):
    numbers = ["0"] * n # Initialize array with all "0"s
    result = [] # List to store all valid binary strings

    # solve(index, flag, numbers, result)
    solve(0, True, numbers, result) # Start from index 0, flag=True
    return result


result = generateBinaryStrings(3)
print(f"{result}")
