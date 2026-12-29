"""A computer program can take input from the user and display output to the user. In Python, we can use the input() function to get input from the user and the print() function to display output to the user."""

#input() function-> infromation provided to a program
patient_name = input("Enter the patient's name: ")
age = int(input("Enter the patient's age: "))
print("Patient Name:", patient_name)
print("Patient Age:", age)


# output() function-> information displayed to the user
print("Patient Name:", patient_name)
print("Patient Age:", age)

#input() function returns a string, so if you want to get a number from the user, you need to convert the string to an integer or float using int() or float() functions. In the example above, we used int() to convert the age input to an integer.

age = input("Enter age: ") print(type(age))

#converting the input to an integer or float
age = int(input("Enter age: "))

slice_thickness = float( input("Enter slice thickness in mm: ") ) 
print(slice_thickness)


#input with calculation
number_of_slices = int( input("Enter number of slices: ") ) 
slice_thickness = float( input("Enter slice thickness in mm: ") ) 
scan_coverage = number_of_slices * slice_thickness 
print("Scan Coverage:", scan_coverage, "mm")

#using input with functions
def calculate_coverage(number_of_slices, slice_thickness): 
    return number_of_slices * slice_thickness 
slices = int(input("Enter number of slices: ")) 
thickness = float(input("Enter slice thickness: ")) 
coverage = calculate_coverage(slices, thickness) 
print("Scan Coverage:", coverage, "mm")


# printing multiple values
patient_name = "Sarah"
age = 45
modality = "CT"
print(patient_name, age, modality)

# however, if you want to print a message with the values, you can use string concatenation or formatted strings. Here are some examples:
# using string concatenation
print("Patient Name: " + patient_name + ", Age: " + str(age) + ", Modality: " + modality)

#printing text and variables together using formatted strings
print(f"Patient Name: {patient_name}, Age: {age}, Modality: {modality}")


#formatting output with f-strings
patient_name = "Sarah"
age = 45
print(f"Patient Name: {patient_name}, Age: {age}")

#using f-strings to format numbers
slice_thickness = 0.625
print(f"Slice Thickness: {slice_thickness:.3f} mm")  # .3f formats the number to 3 decimal places


#calculating inside f-strings
number_of_slices = 10
slice_thickness = 0.625
print(f"Scan Coverage: {number_of_slices * slice_thickness:.3f} mm")


#controlling decimal places in output
slice_thickness = 0.625 
print(f"Slice Thickness: {slice_thickness:.2f} mm") # .2f formats the number to 2 decimal places

# special characters in output
print("Patient Name:\tSarah")  # \t adds a tab space
print("Patient Age:\n45")  # \n adds a new line


#creating multiple lines of output
print("""Patient Information:
Name: Sarah
Age: 45
Modality: CT""")  # triple quotes allow for multi-line strings

print("CT Examination") 
print("----------------") 
print("Patient: Sarah") 
print("Age: 45") 
print("Modality: CT") 

