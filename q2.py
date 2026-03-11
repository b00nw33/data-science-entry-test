def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    if not isinstance(lst, list):
        raise TypeError("lst must be a list")
    
    # Create a copy of the list to avoid modifying the original
    modified_list = lst.copy()
    
    # Replace all occurrences of find_val with replace_val
    for i in range(len(modified_list)):
        if modified_list[i] == find_val:
            modified_list[i] = replace_val
    
    return modified_list


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

# Scenario 1
result1 = find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
print(f"Scenario 1: {result1}")

# Scenario 2
result2 = find_and_replace(["apple", "banana", "apple"], "apple", "orange")
print(f"Scenario 2: {result2}")
