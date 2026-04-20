# Declare global variable.
message = 'Hello'

def greet():
    # Declare local variable.
    print('Local', message)

greet()
print('Global', message)