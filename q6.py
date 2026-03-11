def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    # Check if input is a list
    if not isinstance(lst, list):
        raise TypeError("Input must be a list")
    
    # Initialize index for while loop
    index = 0
    
    # Use while loop to iterate through the list
    while index < len(lst):
        # Check if current element is negative
        if lst[index] < 0:
            return lst[index]
        index += 1
    
    # If no negative number found, return "No negatives"
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

# Test scenario 1: [3, 5, -1, 7, -2, 8]
result1 = find_first_negative([3, 5, -1, 7, -2, 8])
print(f"First negative in [3, 5, -1, 7, -2, 8]: {result1}")

# Test scenario 2: [2, 10, 7, 0]
result2 = find_first_negative([2, 10, 7, 0])
print(f"First negative in [2, 10, 7, 0]: {result2}")

# Additional test cases to verify the function works correctly
print(f"First negative in [1, 2, 3]: {find_first_negative([1, 2, 3])}")
print(f"First negative in [-5, -3, -1]: {find_first_negative([-5, -3, -1])}")
print(f"First negative in []: {find_first_negative([])}")
print(f"First negative in [0, -1, 2]: {find_first_negative([0, -1, 2])}")
