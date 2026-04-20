# Global variable.
c = 1

def add():

    # Use of global keyword.
    global c

    # Increment c by 2.
    c = c + 2

    print(c)

add()