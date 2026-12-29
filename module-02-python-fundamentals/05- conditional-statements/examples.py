
# Python uses conditional statements to perform different actions based on different conditions. The most common conditional statements are if, elif, and else.

slice_thickness = 0.625 
if slice_thickness <= 1.0: 
    print("Slice thickness is acceptable.")

# A condition is an expression that evaluates to True or False. In the example above, the condition is slice_thickness <= 1.0. If the condition is True, the code block under the if statement will be executed. If the condition is False, the code block will be skipped.

age = 45 
print(age > 18)


slice_thickness = 1.5 
print(slice_thickness <= 1.0)


# the simplest conditional statement is the if statement. The if statement allows you to execute a block of code only if a certain condition is True. If the condition is False, the code block will be skipped.

age = 15

if age >= 18:
    print("Adult")
else:
    print("Minor")

# the else statement allows you to execute a block of code if the condition in the if statement is False. The else statement is optional, but it can be useful for handling cases where the condition is not met.


slice_thickness = 0.625 
if slice_thickness <= 1.0: 
    print("Slice thickness is acceptable.") 
else: 
    print("Slice thickness is greater than 1.0 mm.")



#the elif statement allows you to check multiple conditions. You can use as many elif statements as you need, and they will be checked in order. If one of the conditions is True, the corresponding code block will be executed, and the rest of the elif statements will be skipped.

age = 65 
if age < 18: 
    print("Minor") 
elif age < 65: 
    print("Adult") 
else: 
    print("Older adult")


# multiple conditions can be combined using logical operators such as and, or, and not. The and operator returns True if both conditions are True, the or operator returns True if at least one condition is True, and the not operator negates the condition.

score = 85 
if score >= 90: 
    print("Excellent") 
elif score >= 80: 
    print("Very Good") 
elif score >= 70: 
    print("Good") 
elif score >= 60: 
    print("Pass") 
else: 
    print("Needs Improvement")



# Conditional statements can copmare text as well as numbers

modality = "CT" 
if modality == "CT": 
    print("CT examination selected.")














# we can also elif:

modality = "MRI" 
if modality == "CT": 
    print("CT examination") 
elif modality == "MRI": 
    print("MRI examination") 
else: 
    print("Other examination")

# compining conditions with logical operators

age = 45 
contrast_used = True 
if age >= 18 and contrast_used: 
    print("Adult examination with contrast.")


modality = "MRI" 
if modality == "CT" or modality == "MRI": 
    print("Medical imaging examination.")

# Using input with conditional statements


# Using input with conditional statements

age = int(input("Enter patient age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")


slice_thickness = float( input("Enter slice thickness in mm: ") )
if slice_thickness <= 1.0: print("Slice thickness is within the selected limit.") 
else: print("Slice thickness exceeds the selected limit.")