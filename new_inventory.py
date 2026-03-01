new_inventory = {
    "AI Fundamentals": 12,
    "Cybersecurity": None,
    "Blockchain": 8,
    "IoT Basics": None,
    "DevOps": 15
}

for book, stock in new_inventory.items():
    if stock is None:   
        new_inventory[book] = 0   

print("Cleaned Inventory:")
for book, stock in new_inventory.items():
    print(f"{book}: {stock}")