# Program: Expressions Demonstration
# Author: Al Vincent Bisoña
# Topic: Expressions (with variables & I/O)

# Expressions are combinations of values, variables, and operators
# that Python evaluates to produce another value.
# This program demonstrates arithmetic, combined, relational,
# and input-based expressions.

# Example 1: Arithmetic Expressions
x = 10      # variable assignment
y = 3       # another variable

# Addition, subtraction, multiplication, division
sum_result = x + y        # expression using +
diff_result = x - y       # expression using -
prod_result = x * y       # expression using *
quot_result = x / y       # expression using /

print("Arithmetic Expressions:")
print("x + y =", sum_result)
print("x - y =", diff_result)
print("x * y =", prod_result)
print("x / y =", quot_result)

# Example 2: Combined Expressions
combined = (x + y) * (x - y)
print("\nCombined Expression (x+y)*(x-y) =", combined)

# Example 3: Relational Expressions
print("\nRelational Expressions:")
print("x > y =", x > y)
print("x == y =", x == y)
print("x != y =", x != y)


# Example 4: Input-based Expression
try:
    user_num = int(input("\nEnter a number: "))
    expression_result = (user_num + x) * y
    print("Result of (user_num + x) * y =", expression_result)
except ValueError:
    print("Invalid input! Please enter a whole number only.")

# End of Program