""" A list is a collection of values or items in a particular order. Lists are mutable, meaning that you can change their content without changing their identity. """

# Creating a list
slice_thicknesses = [0.62, 1.25, 2.5, 5.0]
print(slice_thicknesses)

# Accessing list elements, Python indexing starts at 0
print(slice_thicknesses[0])  # First element
print(slice_thicknesses[1])  # Second element
print(slice_thicknesses[2])  # Third element
print(slice_thicknesses[3])  # Fourth element


# Medical imaging modalities can be stored in a list
modalities = ["CT", "MRI", "PET", "Ultrasound"]
print(modalities[2])

# len()
ct_slices = [1, 2, 3, 4, 5] 
print(len(ct_slices))

# Adding elements to a list
ct_slices.append(6)
print(ct_slices)

# Removing elements from a list
ct_slices.remove(3)
print(ct_slices)

#looping through a list
modalities = ["CT", "MRI", "PET", "Ultrasound"]
for modality in modalities:
    print(modality)



#sort() method
slice_thicknesses = [0.62, 1.25, 2.5, 5.0]
slice_thicknesses.sort()
print(slice_thicknesses)


""" A dictionary is a collection of key-value pairs. Dictionaries are mutable, meaning that you can change their content without changing their identity. """

patient = { "name": "Sarah", "age": 54, "modality": "CT", "slice_thickness": 0.625 }# the key tells us what the value represents, and the value is the actual data.
print(patient["name"])


#accessing dictionary values
print(patient["age"])
print(patient["modality"])
print(patient["slice_thickness"])


# Adding a new key-value pair to a dictionary
patient["weight"] = 70


#Removing a key-value pair from a dictionary
ct_examination = { "patient": "Sarah", "modality": "CT", "slice_thickness": 0.625, "number_of_slices": 450, "contrast_used": True }

del ct_examination["contrast_used"] # we can remove a key-value pair from a dictionary using the del statement. The del statement removes the key-value pair from the dictionary, and the key is no longer accessible.

ct_examination.pop("contrast_used") # pop() method removes the key-value pair from the dictionary and returns the value associated with the key. If the key is not found, it raises a KeyError.

#checking if a key exists in a dictionary
if "contrast_used" in ct_examination:
    print("Contrast was used in the CT examination.")

# looping through a dictionary
for key, value in ct_examination.items():
    print(key, ":", value)

## sorting a dictionary by keys
sorted_ct_examination = dict(sorted(ct_examination.items()))


## sorting a dictionary by values
sorted_ct_examination_by_values = dict(sorted(ct_examination.items(), key=lambda item: item


#list and dictionaries together

ct_examinations = [ { "patient": "Sarah", "slice_thickness": 0.625, "slices": 450 }, { "patient": "John", "slice_thickness": 1.0, "slices": 320 }, { "patient": "Emma", "slice_thickness": 0.5, "slices": 600 } ]

#accessing nested data structures
print(ct_examinations[0]["patient"])  # Accessing the first patient's name
print(ct_examinations[1]["slice_thickness"])  # Accessing the second patient's slice thickness


#processing multiple examinations
for examination in ct_examinations: 
    print("Patient:", examination["patient"]) 
    print("Slice Thickness:", examination["slice_thickness"]) 
    print("Number of Slices:", examination["slices"]) 
    print()


    