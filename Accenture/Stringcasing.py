# Given a string you are requested to determine whether it should be converted to all uppercase or all lowercase, depending on the count of uppercase and lowercase letters in the string.
# Example 1:

# Input : AbCdEfG

# Output : ABCDEFG

# Explanation : Count of letters in uppercase are more than lowercase so the entire string is converted to uppercase

def convert_string(s):
    upper_count = sum(1 for c in s if c.isupper())
    lower_count = len(s) - upper_count  # Since remaining will be lowercase
    if upper_count > lower_count:
        return s.upper()
    else:
        return s.lower()

# DRIVER FUNC
input_str = "AbCdEfG"
print(convert_string(input_str))