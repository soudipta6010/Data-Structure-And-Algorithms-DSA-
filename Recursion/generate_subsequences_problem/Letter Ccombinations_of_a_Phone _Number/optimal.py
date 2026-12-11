def solve(index, subset, digits, result):
    my_dict = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz",
            }
    
    if index >= len(digits):
        result.append("".join(subset))
        return
    for ch in my_dict[digits[index]]:
        subset.append(ch)
        solve(index + 1, subset, digits, result )         
        subset.pop()



def letterCombinations(digits):
    if not digits:
        return []
    result = []
    solve(0, [], digits, result) 
    return result   


arr = ["23"]
digits = "".join(arr)
print(letterCombinations(digits))