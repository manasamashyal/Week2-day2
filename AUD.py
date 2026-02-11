student = {
    "Name" : "Manasa",
    "USN" : "2JH23CS404",
    "Branch" : "CSE",
    "Marks" : "85"
}

print("Original Dictionary:")
print(student)

student["Year"] = "4th"

print("\nAfter Adding Year: ")
print(student)

student["Marks"] = 98
print("\nAfter Updating Marks:")
print(student)

del student["Branch"]

print("\n After deleting the Branch: ")
print(student)





