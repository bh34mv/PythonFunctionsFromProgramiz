def find_sum(*numbers):
    result = 0
    
    for num in numbers:
        result = result + num
    
    print("Sum = ", result)

# Function call with 3 arguments.
find_sum(1, 2, 3)

# Function call with 2 arguments.
find_sum(4, 9)