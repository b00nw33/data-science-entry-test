def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # Check if both inputs are numeric (int or float)
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        raise TypeError("Both num and divisor must be numeric")
    
    # Check for division by zero
    if divisor == 0:
        return False
    
    # Check divisibility using modulo operator
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

# Test scenario 1: 10, 2
result1 = check_divisibility(10, 2)
print(f"Is 10 divisible by 2? {result1}")

# Test scenario 2: 7, 3
result2 = check_divisibility(7, 3)
print(f"Is 7 divisible by 3? {result2}")

# Additional test cases to verify the function works correctly
print(f"Is 15 divisible by 5? {check_divisibility(15, 5)}")
print(f"Is 17 divisible by 4? {check_divisibility(17, 4)}")
print(f"Is 0 divisible by 5? {check_divisibility(0, 5)}")
print(f"Is 10 divisible by 0? {check_divisibility(10, 0)}")
