# Aim: task 1 To check whether a number is neither None nor zero
# and whether it is positive using assert.

def check_positive_number(number):
    assert number is not None and number != 0, \
        "Number should not be None or Zero"

    assert number > 0, "Number should be positive"

    return "Positive number is valid"


print(check_positive_number(10))

# Output:
# Positive number is valid
