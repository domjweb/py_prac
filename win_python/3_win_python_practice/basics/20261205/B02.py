'''
All of the B02 exercises
'''

print("------------------------------------------------------------------------------------------------------------")

int_num = 8
float_num = 17.5

# print(type(int_num))
# print(type(float_num))

add_num = 2 + 2
subtract_num = 4 - 2
multiply_num = 4 * 2
divide_num = 8 / 2
print(f"addition: {add_num}, subtraction: {subtract_num}, multiplication: {multiply_num}, division: {divide_num}")


always_float = 8 / 2.5
never_float = 8 // 2.5

print(f"regular division (will always output a float): {always_float} \nfloor division (will never give a float) {never_float}")
fd_bug_reasoning = """
-------------------------------------------------------------------------------------------------------------------
What I have above is wrong. (at least as far as the floor division goes)
Floor division `//` keeps the types it's given.
If both numbers are an int, I will get an int.
If EITHER number is a float, I will get a float.

Below I have the right comparisons reflected.
"""

always_float = 8 / 2.5
always_float_2 = 8 / 3
never_float = 7 // 2
never_float_2 = 9 // 2

print(
    f"""{fd_bug_reasoning}
    -----------------------------------------
    always float example #1: {always_float}
    always float example #2: {always_float_2}
    never float example #1: {never_float}
    never float example #2: {never_float_2}
    """)

is_it_even_true = 8 % 2
is_it_even_false = 7 % 2

print(
    f"""even: {is_it_even_true} and odd: {is_it_even_false}
    is it even? {bool(is_it_even_true)} | is it odd? {bool(is_it_even_false)}
    """)

rounded_down = round(8.4)
rounded_up = round(8.5)
abs_pos = abs(80)
abs_neg = abs(-80)

print(f"rounded down: {rounded_down} \nrounded up: {rounded_up} \nabsolute positive: {abs_pos} \nabsolute negative: {abs_neg}")

new_var = 8

print(f"new variable: {new_var}")

new_var = 13

print(f"new variable 2: {new_var}")

new_var += 4

print(f"new variable 3: {new_var}")

new_var -= 8

print(f"new variable 4: {new_var}")

a_num = 8.5

print(f"a number as a number: {a_num}")
print(f"a number as a string: {str(a_num)}")
print(f"a number as a float: {float(a_num)}")
print(f"a number as a boolean: {bool(a_num)}")

# print(f"What error type do you get here? {int("hello")}")




print("------------------------------------------------------------------------------------------------------------")

