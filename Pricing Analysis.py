# Task 2: Nested Conditional Pricing Analysis

prices = {
    "Python Basics": 450,
    "Data Science": 850,
    "Web Development": 550,
    "Machine Learning": 950,
    "Database Design": 650,
    "Cloud Computing": 750
}

for book in inventory:
    stock = inventory[book]
    price = prices[book]
    
    
    if stock < 10:
      
        if price > 700:
            print(f"{book}: High-value restock needed")
        else:
            print(f"{book}: Standard restock needed")
    else:
        
        if price > 700:
            print(f"{book}: Premium item, stock OK")
        else:
            print(f"{book}: Standard item, stock OK")