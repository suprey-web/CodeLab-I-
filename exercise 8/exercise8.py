# List of names to search through
names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]

# Get user input and check list membership
search_term = input("Enter a name to search: ")
if search_term in names:
    print(f"{search_term} was found in the list!")
else:
    print(f"{search_term} was not found in the list.")