# Outside function.
def outer():
    message = 'local'

    # Nested function.
    def inner():

        # Declare nonlocal variable.
        nonlocal message

        message = 'nonlocal'
        print("inner:", message)

    inner()
    print("outer:", message)

outer()