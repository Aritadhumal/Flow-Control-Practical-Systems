inventory = {
    "Python Basics": 15,
    "Data Science": 8,
    "Web Development": 12,
    "Machine Learning": 5,
    "Database Design": 3,
    "Cloud Computing": 18
}

reorder_list = {}   

for book, stock in inventory.items():   
    if stock < 10:
        needed = 10 - stock
        print(f"Reorder {book}: Need {needed} more books")
        reorder_list[book] = needed   
    else:
        print(f"{book}: Stock sufficient")

print("\nReorder List:")
print(reorder_list)