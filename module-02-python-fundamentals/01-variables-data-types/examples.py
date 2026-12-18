
""" Imagine you are analyzing a CT examination. Instead of repeatedly typing the slice thickness throughout your program, you can store it in a variable. and then use that variable whenever you need to reference the slice thickness.  Python creates variables automatically when you assign a value. We display the value of a variable by using the print() function. """

slice_thickness = 1.25
patient_name = "Sarah Johnson"

patient = "John Smith" 
age = 57 
slice_thickness = 1.0

print (patient_name)
print(slice_thickness)
print(patient)
print(age)
print(slice_thickness)


patient_age = 45
patient_height = 1.72
patient_weight = 74

print(patient_age)
print(patient_height)
print(patient_weight)

patient_age = 45
patient_height = 1.72
patient_weight = 74

bmi = patient_weight / patient_height**2

print("BMI:", bmi)


dose = 2.5
number_of_fractions = 20

total_dose = dose * number_of_fractions

print("Total dose:", total_dose, "Gy")
=======
""" Python supports several built-in data types. You can also use the type() 
function to determine the data type of a variable. """

slice_thickness = 0.62
contrast_used = True 
print(type(contrast_used))

print(type(patient_name))
print(type(age))
print(type(slice_thickness))
