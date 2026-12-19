""" An operator is a symbol or keyword used to perform an operation."""


a = 10 
b = 5 
result = a + b 
print(result)

"""Arithmetic operators are used to perform mathematical calculations."""

number_of_images = 200 
additional_images = 50 
total_images = number_of_images + additional_images 
print(total_images)

initial_hu = 120 
final_hu = 80 
difference = initial_hu - final_hu 
print(difference)


"""Multiplication and division are two of the most common mathematical operations. In Python, you can use the * operator for multiplication and the / operator for division."""

number_of_slices = 400 
slice_thickness = 0.625 
scan_coverage = number_of_slices * slice_thickness 
print(scan_coverage)


total_images = 500 
number_of_series = 5 
average_images = total_images / number_of_series 
print(average_images)


"""Floor division can be useful when dividing items into complete groups."""

total_images = 10 
groups = 3 
result = total_images // groups 
print(result)

"""Modulo: The % operator returns the remainder after division."""

total_images = 10 
groups = 3 
remainder = total_images % groups 
print(remainder)

"""Comparison operators are used to compare two values.
The == operator checks whether two values are equal,greater than or equal to, less than or equal to, greater than, and less than."""

slice_thickness = 1.0
print(slice_thickness == 1.0)

slice_thickness = 1.5
print(slice_thickness <= 1.0)

hu_value = 150
print(hu_value > 100)

slice_thickness = 0.5 
print(slice_thickness < 1.0)

"""Logical operators are used to combine conditional statements. The and operator returns True if both statements are true. The or operator returns True if one of the statements is true. The not operator reverses the result, returning False if the result is true."""

age = 50
contrast_used = True
result = age > 18 and contrast_used == True
print(result)

modality = "CT"
result = modality == "CT" or modality == "MRI"
print(result)

contrast_used = True
print(not contrast_used)

"""Assignment operators are used to assign values to variables. The += operator adds a value to a variable and assigns the result to that variable. The -= operator subtracts a value from a variable and assigns the result to that variable. The *= operator multiplies a variable by a value and assigns the result to that variable. The /= operator divides a variable by a value and assigns the result to that variable."""

number_of_images = 100
number_of_images += 50
print(number_of_images)

"""Expressions

An expression is a combination of values, variables, and operators that produces a result."""

number_of_slices = 400
slice_thickness = 0.625
coverage = number_of_slices * slice_thickness
print(coverage)
