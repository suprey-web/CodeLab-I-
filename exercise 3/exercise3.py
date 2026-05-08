# Initial dictionary with predefined data
personal_info = {
    "Name": "Suprime",
    "Hometown": "Kathmandu",
    "Age": 18
}

# Print dictionary values using an f-string
print(f"Name: {personal_info['Name']}\nHometown: {personal_info['Hometown']}\nAge: {personal_info['Age']}")

# Collect user details
Name = input("Enter your full name: ")
Hometown = input("Enter your hometown: ")
Age_input = input("Enter your age: ")

# Validate age input and store in a second dictionary
if Age_input.isdigit():
    Age = int(Age_input)
    
    personal_info2 = {
        "Name": Name,
        "Hometown": Hometown,
        "Age": Age
    }

    # Print user-provided details
    print(f"Name: {personal_info2['Name']}\nHometown: {personal_info2['Hometown']}\nAge: {personal_info2['Age']}")
else:
    print("Please enter a numeric value for age.")