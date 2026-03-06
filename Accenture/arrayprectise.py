# The function accepts an integer array 'a' of size m. Replace each number of array with nearest smaller number on its right in the array.
# Assumption : All integers are > 0

# Note:

#     Return null if array is null
#     Replace number with '-1' , if no number is present on its right

# Example 1:

# Input:

# 3 2 11 7 6 5 6 1

# Output:

# 2 1 7 6 5 1 1 -1

# Explanation:

# Every number is replaced with 1st smaller number on its right


def next_smaller_number(a):
    if a is None:
        return None
    
    m = len(a)
    result = [-1] * m
    stack = []
    
    for i in range(m-1, -1, -1):
        while stack and stack[-1] >= a[i]:
            stack.pop()
        
        if stack:
            result[i] = stack[-1]
        
        stack.append(a[i])
    
    return result

# Driver program to test above function
input_list = [3, 2, 11, 7, 6, 5, 6, 1]
output = next_smaller_number(input_list)
print(output)  

# This code is contributed by Shruti Sen