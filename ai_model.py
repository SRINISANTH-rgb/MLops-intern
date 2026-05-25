def get_even_numbers(number_list):
    """Filters a list and returns only the even numbers."""
    # List comprehension: elegant and fast
    return [num for num in number_list if num % 2 == 0]

# Test the function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = get_even_numbers(numbers)

print(f"Original list: {numbers}")
print(f"Even numbers:   {even_numbers}")